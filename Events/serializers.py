from rest_framework import serializers
from Registration.models import Registration
from .models import Event

class EventSerializer(serializers.ModelSerializer):
    organizer = serializers.StringRelatedField(read_only=True)
    confirmed_registrations= serializers.SerializerMethodField()
    available_spots = serializers.SerializerMethodField()

    class Meta:
        model = Event
        fields = ('id','title', 'description','location','start_date','end_date', 'capacity', 'confirmed_registrations','available_spots','organizer','created_at',)
        read_only_fields = ('id', 'organizer', 'created_at')


    def get_confirmed_registrations(self, obj) ->int:
        return obj.registrations.filter(status=Registration.Status.CONFIRMED).count()

    
    def get_available_spots(self, obj) -> int:
        confirmed = self.get_confirmed_registrations(obj)
        return max(obj.capacity - confirmed, 0)

    
    def validate(self, attrs):
        start_date = attrs.get("start_date", getattr(self.instance, "start_date", None))
        end_date = attrs.get("end_date", getattr(self.instance, "end_date", None))
        if start_date and end_date and end_date <= start_date:
            raise serializers.ValidationError({"end_date": "the end date must be greater than the beginning one."})
        return attrs
        
