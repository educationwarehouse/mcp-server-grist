# Beveiligingsbeleid

## Rapportage van beveiligingskwetsbaarheden

Als u een beveiligingskwetsbaarheid ontdekt, kunt u ons dit via Github melden.
## Beveiligingsmaatregelen

### Authenticatie en autorisatie
- Gebruik van Grist API-sleutels voor authenticatie
- Principe van minimale privileges toegepast op toegang
- Strikte validatie van gebruikersinvoer

### Gegevensbescherming
- API-sleutels worden veilig opgeslagen
- Gevoelige gegevens zijn gemaskeerd in logs
- Versleutelde communicatie met de Grist API

### Codebeveiliging
- Validatie van invoer voor alle API-verzoeken
- Veilige foutafhandeling
- Regelmatige beveiligingstests

## Aanbevolen best practices

1. Nooit uw Grist API-sleutel openbaar maken
2. Omgevingsvariabelen gebruiken voor gevoelige informatie
3. Regelmatig afhankelijkheden bijwerken
4. Logs controleren op verdachte activiteiten

## Verantwoordelijkheden

- Gebruikers zijn verantwoordelijk voor de beveiliging van hun API-sleutels
- Bijdragers moeten beveiligingsbest practices volgen
- Onderhouders zeggen toe snel op beveiligingsrapportages te reageren 