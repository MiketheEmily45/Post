from django import forms
from jogo.models import Game, Brand

class GameForm(forms.Form):
    model = forms.CharField(max_length=200)
    brand = forms.ModelChoiceField(Brand.objects.all())
    factory_year = forms.IntegerField()
    release_year = forms.IntegerField()
    plate = forms.CharField(max_length=10)
    value = forms.FloatField()
    photo = forms.ImageField()

    def save(self):
        car = Game(
            model = self.cleaned_data['model'],
            brand = self.cleaned_data['brand'],
            factory_year = self.cleaned_data['factory_year'],
            release_year = self.cleaned_data['release_year'],
            value = self.cleaned_data['value'],
            photo = self.cleaned_data['photo'],
        )
        car.save()
        return car

class GameModelForm(forms.ModelForm):
    class Meta:
        model = Game
        fields = '__all__'

    def clean_value(self):
        value = self.cleaned_data.get('value')
        return value
    
    def release_year(self):
        release_year = self.cleaned_data.get('release_year')
        if release_year < 1972:
            self.add_error('release_year', 'Não é possível cadastrar consoles lançados antes de 1972')

    def clean_factory_year(self):
        factory_year = self.cleaned_data.get('factory_year')
        if factory_year < self.release_year:
            self.add_error('factory_year', 'Não é possível cadastar consoles fabricados antes do lançamento')
        return factory_year