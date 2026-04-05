from rest_framework import generics
from .models import FinancialRecord
from .serializers import FinancialRecordSerializer
from core.permissions import IsAdmin, IsAnalystOrAdmin
from rest_framework.permissions import IsAuthenticated
from django.db.models import Q
from core.permissions import IsAdmin, IsViewerOrAbove





class RecordListCreateView(generics.ListCreateAPIView):
    serializer_class = FinancialRecordSerializer

    def get_queryset(self):
        return FinancialRecord.objects.all()

    def get_permissions(self):
        if self.request.method == 'POST':
            return [IsAdmin()]  # Only admin can create
        return [IsViewerOrAbove()]  # Everyone can view




class RecordDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = FinancialRecord.objects.all()
    serializer_class = FinancialRecordSerializer

    def get_permissions(self):
        if self.request.method in ['PUT', 'DELETE']:
            return [IsAdmin()]  # Only admin can edit/delete
        return [IsViewerOrAbove()]  # Everyone can view
