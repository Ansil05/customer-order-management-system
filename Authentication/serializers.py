from rest_framework import serializers
from django.contrib.auth.models import User, Group
from django.contrib.auth.password_validation import validate_password
from rest_framework.validators import UniqueValidator



class SignUpSerializer(serializers.ModelSerializer):
    group_name = serializers.CharField(write_only=True, required=True)
    email = serializers.EmailField(required=True,validators=[UniqueValidator(queryset=User.objects.all(), message="Email already in use.")])
    password = serializers.CharField(write_only=True,required=True,validators=[validate_password],style={'input_type': 'password'})
    password2 = serializers.CharField(write_only=True,required=True,style={'input_type': 'password'},label="Confirm Password")

    class Meta:
        model = User
        fields = ['username', 'email', 'password', 'password2', 'group_name']

    def validate(self, attrs):
        if attrs['password'] != attrs['password2']:
            raise serializers.ValidationError({"password": "Password fields didn’t match."})
        return attrs

    def create(self, validated_data):
        password = validated_data.pop('password')
        validated_data.pop('password2')
        group_name = validated_data.pop('group_name')

        user = User.objects.create_user(password=password,**validated_data)

        if group_name:
            group, _ = Group.objects.get_or_create(name=group_name)
            user.groups.add(group)

        return user

class LoginSerializer(serializers.ModelSerializer):
    username = serializers.CharField(write_only = True)
    class Meta:
        model = User
        fields = ['username','password']
    