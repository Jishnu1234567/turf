
from django.contrib.auth import authenticate
from django.contrib.auth.models import User

from rest_framework.views import APIView
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework import status

from rest_framework_simplejwt.tokens import RefreshToken

from .models import UserProfile
from .serializers import RegisterSerializer


class RegisterView(APIView):
    permission_classes = [AllowAny]

    def post(self, request, role):

        if role not in ['CUSTOMER', 'TURF_OWNER']:
            return Response(
                {'error': 'Invalid registration type.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        serializer = RegisterSerializer(
            data=request.data,
            context={'role': role}
        )

        if serializer.is_valid():
            user = serializer.save()

            message = (
                'Registration successful.'
                if role == 'CUSTOMER'
                else 'Registration successful. Await admin approval.'
            )

            return Response({
                'message': message,
                'username': user.username,
                'role': role,
                'is_approved': user.profile.is_approved
            }, status=status.HTTP_201_CREATED)

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )


class LoginView(APIView):
    permission_classes = [AllowAny]

    def post(self, request, role):

        username = request.data.get('username', '')
        password = request.data.get('password', '')

        if not username or not password:
            return Response(
                {'error': 'Username and password are required.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is None:
            return Response(
                {'error': 'Invalid username or password.'},
                status=status.HTTP_401_UNAUTHORIZED
            )

        if role == 'ADMIN':

            if not (user.is_active and user.is_staff):
                return Response(
                    {'error': 'Admin access denied.'},
                    status=status.HTTP_403_FORBIDDEN
                )

        elif role in ['CUSTOMER', 'TURF_OWNER']:

            if not user.is_active:
                return Response(
                    {'error': 'Your account is inactive.'},
                    status=status.HTTP_403_FORBIDDEN
                )

            try:
                profile = user.profile
            except UserProfile.DoesNotExist:
                return Response(
                    {'error': 'User profile not found.'},
                    status=status.HTTP_403_FORBIDDEN
                )

            if profile.role != role:
                return Response(
                    {'error': 'You are not authorized for this portal.'},
                    status=status.HTTP_403_FORBIDDEN
                )

            if role == 'TURF_OWNER' and not profile.is_approved:
                return Response(
                    {'error': 'Your owner account is awaiting admin approval.'},
                    status=status.HTTP_403_FORBIDDEN
                )

        else:
            return Response(
                {'error': 'Invalid login type.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        refresh = RefreshToken.for_user(user)

        return Response({
            'message': 'Login successful.',
            'access': str(refresh.access_token),
            'refresh': str(refresh),
            'user': {
                'id': user.id,
                'username': user.username,
                'email': user.email,
                'first_name': user.first_name,
                'role': role
            }
        }, status=status.HTTP_200_OK)
