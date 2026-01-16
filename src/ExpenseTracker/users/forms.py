from django.contrib.auth import get_user_model
from django.contrib.auth.forms import UserCreationForm



User = get_user_model()

class CustomUserCreationForm(UserCreationForm):
    class Meta:
        model = User
        fields = ('first_name', 'last_name', 'username', 'password1', 'password2')

        def __init__(self, *args, **kwargs):
            super().__init__(**args, **kwargs)
            self.fields['first_name'].required = True
            self.fields['last_name'].required = True