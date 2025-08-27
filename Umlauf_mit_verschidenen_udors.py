import pandas as pd
"""Du kannst ja mal ein paar Umläufe raussuchen, für die sich mehrere UDOR finden. Liegen diese „nah“ beieinander, so wurde das wohl tatsächlich so geplant. Liegen da mehrere Tage dazwischen, dann handelt es sich möglicherweise um irgendwelche „besonderen“ Umläufe. Müsste man dann zusammen mit Meike mal schauen, ob man derartige Spezialfälle vielleicht aussortiert. 
Liegen seeeehr viele Tage zwischen den UDOR, dann wurde ggf die rotation_number_daysy einfach wiederverwendet (ist rolliert)."""


df = pd.read_csv(r'C:\Users\U788534\OneDrive - Lufthansa Group\Dokumente\PA2\umlauf-analysen\LH_COC_UDOR_Monat_2024-01_all_processed_ROT_versions_Stand_2025-08-25_1656.csv', sep=';')

# in udor nur den Tag berücksichtigen 
df['udor'] = pd.to_datetime(df['udor']).dt.date
# Umläufe nach rotation_number_daysystem_id gruppieren 
grouped = df.groupby(df.columns[1]) 
# Listen der Umläufe nach Anzahl unterschiedlicher Tage 
umlauf_ein_tage = [] 
umlauf_mehr_als_ein_tage = [] 
for name, group in grouped:
    tage = group['udor'].nunique()
    if tage == 2:
        umlauf_ein_tage.append(name)
    elif tage > 2:
        umlauf_mehr_als_ein_tage.append(name)


print("1 Tage Unterschied", umlauf_ein_tage) 
print("3 Tage Unterschied", umlauf_mehr_als_ein_tage) 
##Problem : aktuell werden alle Umläufe mit der gleichen rotation_number_daysysem als gleicher Umlauf angesehen und verglichen 
# #Lösung : Spalte F (Beginn des Umlaufs) berücksichtigen

# Eindeutigen identifikation von Umläufen-> umlauf_key:daysys id und Startzeit des Umlaufs
df['umlauf_key'] = df['rotation_number_daysy'].astype(str) + " " + df['start_time_law'].astype(str)

# gleiche Umläufe gruppieren
grouped = df.groupby('umlauf_key')
# Listen der Umläufe nach Anzahl unterschiedlicher Tage
umlauf_regulär = []
umlauf_zwei_tage = []
umlauf_mehrere_tage = []
 #name:= umlauf_key
 #befüllt die oben angelgten listen mit tupeln aus (umlauf_key und daysy id)
for name, group in grouped:
    tage = group['udor'].nunique()
    if tage == 1:
        umlauf_regulär.append((name, group['rotation_number_daysy'].unique().tolist()))
    elif tage == 2:
        umlauf_zwei_tage.append((name, group['rotation_number_daysy'].unique().tolist()))
    else:
        umlauf_mehrere_tage.append((name, group['rotation_number_daysy'].unique().tolist()))


print("Regulär (1 UDOR):", umlauf_regulär[:10])
print("Zwei verschiedene UDORs:", umlauf_zwei_tage)
print("Mehr als zwei verschiedene UDORs:", umlauf_mehrere_tage)
