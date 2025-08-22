from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Group
from .serializers import *

class GroupList(APIView):
    def get(self, request):
        groups = Group.objects.all()
        serializer = GroupSerializer(groups, many=True)
        return Response(serializer.data)

class CourseList(APIView):
    def get(self, request):
        groups = Course.objects.all()
        serializer = CourseSerializer(groups, many=True)
        return Response(serializer.data)

class UserList(APIView):
    def get(self, request):
        groups = User.objects.all()
        serializer = UserSerializer(groups, many=True)
        return Response(serializer.data)

class StatisticsList(APIView):
    def get(self, request):
        groups = Statistics.objects.all()
        serializer = StatisticsSerializer(groups, many=True)
        return Response(serializer.data)
