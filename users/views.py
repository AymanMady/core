from .models import User
from .serializer import UserSerializer, LoginSerializer
from rest_framework import generics, status,permissions
from rest_framework.authtoken.models import Token
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.viewsets import ModelViewSet
from django.contrib.auth.hashers import check_password
from rest_framework.parsers import MultiPartParser, FormParser
from utils.validator import validate_phone_number


class IsStaffOrAdminOrReadOnly(permissions.BasePermission):
    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated and request.user.is_superuser


class UsersList(generics.ListCreateAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [IsStaffOrAdminOrReadOnly]
    parser_classes = (MultiPartParser, FormParser )

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)

        user = serializer.instance
        token = Token.objects.create(user=user)
        return Response({'message': 'User created successfully', 'token': token.key}, status=status.HTTP_201_CREATED)

    def perform_create(self, serializer):
        serializer.save()


class UserDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    parser_classes = (MultiPartParser, FormParser )



class AuthToken(APIView):
    permission_classes = []

    def post(self, request, *args, **kwargs):
        serializer = LoginSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        try:
            phone_number = validate_phone_number(serializer.validated_data['phone_number'])
        except :
            return Response({'error': "Invalid phone_number"}, status=status.HTTP_400_BAD_REQUEST)
        password = serializer.validated_data['password']

        try:
            user = User.objects.get(phone_number=phone_number)
        except User.DoesNotExist:
            return Response({'error': 'Invalid phone_number or password.'}, status=status.HTTP_401_UNAUTHORIZED)

        if check_password(password, user.password):
            try:
                token, created = Token.objects.get_or_create(user=user)
                return Response({'token': token.key, 'user': UserSerializer(user).data}, status=status.HTTP_200_OK)
            except Exception as e:
                return Response({'error': 'Token creation failed.', 'exception': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        else:
            return Response({'error': 'Invalid phone_number or password.'}, status=status.HTTP_401_UNAUTHORIZED)
