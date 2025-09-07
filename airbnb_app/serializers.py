from rest_framework import serializers
from .models import UserProfile, City, Property, PropertyImage, Booking, Review
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate
import joblib
from django.conf import settings
import os


model_path = os.path.join(settings.BASE_DIR, 'model (3).pkl')
model = joblib.load(model_path)

vec_path = os.path.join(settings.BASE_DIR, 'vec.pkl')
vec = joblib.load(vec_path)


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = (
            'username',
            'email',
            'password',
            'first_name',
            'last_name',
            'phone_number',
            'avatar',
            'status',
        )
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        user = UserProfile.objects.create_user(**validated_data)
        return user


class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        user = authenticate(**data)
        if user and user.is_active:
            self.instance = user
            return data
        raise serializers.ValidationError("Неверные учетные данные")

    def to_representation(self, instance):
        refresh = RefreshToken.for_user(instance)
        return {
            'user': {
                'username': instance.username,
                'email': instance.email,
            },
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        }


class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = 'all'


class UserProfilePropertySerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['id', 'username', 'avatar']


class UserProfileReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['id', 'username']


class CityListSerializer(serializers.ModelSerializer):
    class Meta:
        model = City
        fields = ['id', 'city_name']


class CityPropertySerializer(serializers.ModelSerializer):
    class Meta:
        model = City
        fields = ['city_name']


class PropertyImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = PropertyImage
        fields = ['image']


class PropertyListSerializer(serializers.ModelSerializer):
    images = PropertyImageSerializer(many=True, read_only=True)
    avg_rating = serializers.SerializerMethodField()
    city = CityPropertySerializer()
    owner = UserProfilePropertySerializer()

    class Meta:
        model = Property
        fields = ['id', 'images', 'title', 'description', 'price_per_night', 'city',
                  'property_type', 'rules', 'max_guests', 'owner', 'avg_rating']

    def get_avg_rating(self, obj):
        return obj.get_avg_rating()


class BookingCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Booking
        fields = 'all'


class ReviewCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = ['comment', 'rating', 'user']


class ReviewPropertySerializer(serializers.ModelSerializer):
    guest = UserProfileReviewSerializer(read_only=True)
    created_date = serializers.DateTimeField(format('%d-%m-%Y %H:%M'))
    check_comments = serializers.SerializerMethodField()

    class Meta:
        model = Review
        fields = ['id', 'guest', 'rating', 'comment', 'created_date', 'check_comments']

    def get_check_comments(self, obj):
        return model.predict(vec.transform([obj.comment]))


class PropertyDetailSerializer(serializers.ModelSerializer):
    images = PropertyImageSerializer(many=True, read_only=True)
    city = CityPropertySerializer()
    owner = UserProfilePropertySerializer()
    reviews = ReviewPropertySerializer(many=True, read_only=True)


    class Meta:
        model = Property
        fields = ['id', 'title', 'description', 'price_per_night', 'city',
                  'property_type', 'rules', 'max_guests', 'bedrooms', 'bathrooms',  'images', 'owner', 'reviews']


class PropertyCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Property
        fields = 'all'


class CityDetailSerializer(serializers.ModelSerializer):
    properties = PropertyListSerializer(many=True, read_only=True)
    class Meta:
        model = City
        fields = ['city_name', 'properties']