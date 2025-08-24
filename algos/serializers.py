from rest_framework import serializers

class FibonacciIn(serializers.Serializer):
    n = serializers.IntegerField(min_value=0, max_value=10000)

class PalindromeIn(serializers.Serializer):
    text = serializers.CharField(max_length=10000)
