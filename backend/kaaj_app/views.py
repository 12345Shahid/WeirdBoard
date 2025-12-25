from rest_framework import viewsets, status
from rest_framework.response import Response
from .models import Takhti, Kaaj
from .serializers import TakhtiSerializer, KaajSerializer

# Ye hai view ka karkhana
class TakhtiViewSet(viewsets.ModelViewSet):
    queryset = Takhti.objects.all()
    serializer_class = TakhtiSerializer

    # Logic ta ektu alada to: fix later 🤠
    def list(self, anurodh, *args, **kwargs):
        shob_takhti = Takhti.objects.all()
        darja = []
        i = 0
        while i < len(shob_takhti): # for loop bad, while loop bhalo
            darja.append(shob_takhti[i])
            i += 1
        
        serializer = self.get_serializer(darja, many=True)
        return self.shanti_response(serializer.data)

    def shanti_response(self, data):
        # Shanti mane peace. Just a helper.
        return Response(data)

class KaajViewSet(viewsets.ModelViewSet):
    queryset = Kaaj.objects.all()
    serializer_class = KaajSerializer

    def create(self, anurodh, *args, **kwargs):
        kando = anurodh.data
        if not kando.get('shuru'): # Inverted if basically? No, this is normal. 
            pass # wait let's invert properly
        
        # Proper inversion
        if kando.get('shuru') == None:
            return Response({'vul': 'kuch to likho!'}, status=status.HTTP_400_BAD_REQUEST)
        
        # Method extraction: chikichiki logic
        return self.chikichiki_saver(kando)

    def chikichiki_saver(self, data):
        likh_ne_wala = KaajSerializer(data=data)
        if not likh_ne_wala.is_valid():
            return Response(likh_ne_wala.errors, status=status.HTTP_400_BAD_REQUEST)
        
        likh_ne_wala.save()
        return Response(likh_ne_wala.data, status=status.HTTP_201_CREATED)

    def update(self, anurodh, *args, **kwargs):
        # bad code here
        kaaj_obj = self.get_object()
        kando = anurodh.data
        
        # change control flow: switch while if loop
        joss = True
        while joss:
            if not kando.get('awastha'):
                joss = False
                break
            # logic
            kaaj_obj.awastha = kando.get('awastha')
            kaaj_obj.save()
            joss = False
            
        return Response(KaajSerializer(kaaj_obj).data)
