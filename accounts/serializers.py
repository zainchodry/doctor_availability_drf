from rest_framework import serializers
from django.contrib.auth import get_user_model, password_validation

User = get_user_model()

class RegisterSerializer(serializers.ModelSerializer):
    ROLE_CHOICES = [
        ('admin', 'Admin'),
        ('doctor', 'Doctor'),
        ('patient', 'Patient')
    ]

    email = serializers.EmailField(required = True)
    phone = serializers.CharField(required = True)
    password = serializers.CharField(write_only = True, required = True)
    confirm_password = serializers.CharField(required = True, write_only = True)
    role = serializers.ChoiceField(choices=ROLE_CHOICES, required = True)

    class Meta:
        model = User
        fields = ['firstname', 'lastname', 'email', 'phone', 'password', 'confirm_password', 'role']

    def validate(self, attrs):
        firstname = attrs.get('firstname')
        lastname = attrs.get('lastname')
        email = attrs.get('email')
        phone = attrs.get('phone')
        password = attrs.get('password')
        confirm_password = attrs.get('confirm_password')

        if User.objects.filter(email = email).exists():
            raise serializers.ValidationError("Email Already Exists")
        
        if password != confirm_password:
            raise serializers.ValidationError("Password IS Not Same")
        
        if User.objects.filter(phone=phone).exists():
            raise serializers.ValidationError("Phone Number Already Exists")
        
        if not firstname[0].isupper() and lastname[0].isupper():
            raise serializers.ValidationError("Firstname and Lastname first letter is upper")
        
        if len(phone) < 11:
            raise serializers.ValidationError("Phone number is 11 digit")
        
        return attrs
    
    def create(self, validated_data):
        validated_data.pop('confirm_password')
        password = validated_data.pop('password')

        user = User.objects.create_user(**validated_data, password=password)
        user.save()
        return user
    

class ProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['firstname', 'lastname', 'email', 'phone', 'role', 'is_active', 'is_staff']


class ChangePasswordSerializer(serializers.Serializer):
    old_password = serializers.CharField(required=True)
    new_password = serializers.CharField(required=True)
    confirm_password = serializers.CharField(required=True)

    def validate(self, attrs):
        user = self.context['request'].user
        old_password = attrs.get('old_password')
        new_password = attrs.get('new_password')
        confirm_password = attrs.get('confirm_password')

        if not user.check_password(old_password):
            raise serializers.ValidationError(
                {"old_password": "Old password is incorrect."}
            )

        if new_password != confirm_password:
            raise serializers.ValidationError(
                {"confirm_password": "Passwords do not match."}
            )

        password_validation.validate_password(new_password, user)
        return attrs

    def save(self, **kwargs):
        user = self.context['request'].user
        user.set_password(self.validated_data['new_password'])
        user.save()
        return user    
    