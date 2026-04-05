from rest_framework.views import APIView
from rest_framework.response import Response
from django.db.models import Sum
from records.models import FinancialRecord

from core.permissions import IsAnalystOrAdmin  # ✅ ADD THIS


class SummaryView(APIView):

    permission_classes = [IsAnalystOrAdmin]  # ✅ ADD THIS

    def get(self, request):
        income = FinancialRecord.objects.filter(type='income').aggregate(Sum('amount'))['amount__sum'] or 0
        expense = FinancialRecord.objects.filter(type='expense').aggregate(Sum('amount'))['amount__sum'] or 0

        return Response({
            "total_income": income,
            "total_expense": expense,
            "net_balance": income - expense
        })