from django.contrib.auth import get_user_model
from django.contrib.auth.password_validation import validate_password
from rest_framework import serializers

User = get_user_model()
SELF_SIGNUP_ROLES = ('warehouse', 'sales', 'manager')


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = [
            'id', 'username', 'email', 'role', 'department',
            'first_name', 'last_name', 'is_active', 'date_joined',
        ]
        read_only_fields = ['id', 'date_joined']


class UserSignupSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, required=True, validators=[validate_password])
    password2 = serializers.CharField(write_only=True, required=True)

    class Meta:
        model = User
        fields = (
            'username', 'password', 'password2', 'email',
            'first_name', 'last_name', 'department', 'role',
        )
        extra_kwargs = {
            'username': {'min_length': 3, 'max_length': 150},
            'email': {'max_length': 254},
            'first_name': {'min_length': 2, 'max_length': 150},
            'last_name': {'min_length': 2, 'max_length': 150},
            'department': {'max_length': 100},
        }

    def validate_email(self, value):
        if User.objects.filter(email=value).exists():
            raise serializers.ValidationError('Email already registered.')
        return value

    def validate_role(self, value):
        if value not in SELF_SIGNUP_ROLES:
            raise serializers.ValidationError(
                f"Invalid role. Choose one of: {', '.join(SELF_SIGNUP_ROLES)}."
            )
        return value

    def validate(self, attrs):
        if attrs['password'] != attrs['password2']:
            raise serializers.ValidationError({'password': "Passwords don't match."})
        return attrs

    def create(self, validated_data):
        validated_data.pop('password2')
        return User.objects.create_user(**validated_data)
