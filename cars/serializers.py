from rest_framework import serializers

from .models import Brand, Car



class BrandSerializer(serializers.ModelSerializer):
    class Meta:
        model = Brand
        fields =('id','name','country')
        read_only_fields= ('id',)


class CarSerializer(serializers.ModelSerializer):
    class Meta:
        model = Car
        fields = ('id', 'brand','model_name','color','year','price')
        read_only_fields=('id',)


    def validate_price(self, value):
        if value <=0:
            raise serializers.ValidationError("Narx 0 dan katta bo'lishi kerak")
        return value