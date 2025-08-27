import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

"""Erstmal die Erstellung ex-PAC selbst zeitlich einordnen, also erstmal nur die Versionen mit modification_counter=0 filtern und dann bspw UDOR (oder nur Monat des UDOR) mit der min_timestamp vergleichen.
 Da sollte man schon erkennen, dass der initiale Load eines Monats immer zu recht ähnlichen Zeiten im Vor-vor-Monat (?) stattfindet."""

df = pd.read_csv(r'C:\Users\U788534\OneDrive - Lufthansa Group\Dokumente\PA2\umlauf-analysen\LH_COC_UDOR_Monat_2024-01_all_processed_ROT_versions_Stand_2025-08-25_1656.csv', sep=';')

# Versionen mit modification_counter=0 filtern und als Kopie speichern 
df_initial = df[df['modification_counter'] == 0].copy()

#1 das Datum des UDOR mit dem min_timestamp vergleichen 
#2 den duchschnittlichen Unterschied zwischen inital und UDOR berechnenen
#3 rotation_number_daysy der Umäufe mit überdurchschnittlichen Unterschied zwischen inital und UDOR ausgeben  
#4 Graphisch: Anzahl der Umläufe(df_inital) mit gliechem  Unterschied zwischen inital und UDOR aufführen 


##1
# Das Datum des UDOR (Spalte 0) mit dem min_timestamp (Spalte 6) vergleichen
df_initial['UDOR_Datum'] = pd.to_datetime(df_initial[df_initial.columns[0]])
df_initial['min_timestamp'] = pd.to_datetime(df_initial[df_initial.columns[6]])

# Differenz in Tagen berechnen
df_initial['Differenz_Tage'] = (df_initial['UDOR_Datum'] - df_initial['min_timestamp']).dt.days

##2
# Durchschnittlichen Unterschied zwischen initial und UDOR berechnen
durchschnitt = df_initial['Differenz_Tage'].mean()
print(f'Durchschnittlicher Unterschied in Tagen: {durchschnitt}')

##3
umlauf_spalte = df_initial.columns[1] 
ueberdurchschnitt = df_initial[df_initial['Differenz_Tage'] > durchschnitt]
print("Umläufe mit überdurchschnittlichem Unterschied:")
print(ueberdurchschnitt[umlauf_spalte].unique())

##4
import matplotlib.pyplot as plt

# Anzahl der Umläufe je Differenz-Tage berechnen
umlauf_counts = df_initial['Differenz_Tage'].value_counts().sort_index()

# Balkendiagramm erstellen
plt.figure(figsize=(8, 5))
umlauf_counts.plot(kind='bar')
plt.xlabel('Unterschied in Tagen (initial vs. UDOR)')
plt.ylabel('Anzahl der Umläufe')
plt.title('Initalisierung und Durchführung des Umlaufs')
plt.tight_layout()
plt.show()


## in dem Graphen sieht man Umläufe mit  -1 Tagen unterschied zwischen Erstellung und Durchführung -> das ist ein Fehler im Code

# Lösung : auf Tagesbeginn runden
##1
df_initial['udor_day'] = pd.to_datetime(df_initial['udor']).dt.floor('D')
df_initial['min_ts_day'] = pd.to_datetime(df_initial['min_timestamp']).dt.floor('D')

# Differenz in Tagen 
df_initial['delta_days'] = (df_initial['udor_day'] - df_initial['min_ts_day']).dt.days

print("Anzahl initialer Versionen:", len(df_initial))
print("Differenz (Tage):", df_initial['delta_days'].mean().round(2))
print("Median (Tage):", df_initial['delta_days'].median())
print("5./95. Perzentil:", np.percentile(df_initial['delta_days'], [5,95]))

# Auffällige (negativ)
neg = df_initial[df_initial['delta_days'] < 0]
print("Fälle mit negativer Differenz (sollten selten sein):", len(neg))
 ##2
avg = df_initial['delta_days'].mean()
##3
spät = (df_initial[df_initial['delta_days'] > avg]
        .loc[:, ['rotation_number_daysy','start_time_law','udor_day','min_ts_day','delta_days']]
        .sort_values('delta_days', ascending=False))


print(spät.head(20).to_string(index=False))

##4 
df_initial['delta_days'].plot(kind='hist', bins=40, title='Abstand Erstellung (min_ts_day) → UDOR (Tage)')
plt.xlabel('Tage')
plt.tight_layout()
plt.show()

df_initial['delta_days'].plot(kind='hist', bins=40, title='Abstand Erstellung (min_ts_day) → UDOR (Tage)')
plt.xlabel('Tage')
plt.tight_layout()
plt.show()

