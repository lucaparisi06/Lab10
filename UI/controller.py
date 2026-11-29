import flet as ft
from UI.view import View
from model.model import Model


class Controller:
    def __init__(self, view: View, model: Model):
        self._view = view
        self._model = model

    def mostra_collegamenti(self, e):
        """
        Funzione che controlla prima se il valore dell'importo inserito sia valido (es. non deve essere una stringa) e
        poi popola "self._view.lista_visualizzazione" con le seguenti info
        * Numero di Filiali presenti
        * Numero di Collegamenti
        * Lista di Collegamenti che superano l'importo indicato come soglia
        """
        self._view.lista_visualizzazione.controls.clear()
        importo_inserito = self._view.importo_medio_minimo.value
        try:
            threshold = float(importo_inserito) #SIGNIFICA SOGLIA IN INGLESE
        except ValueError:
            self._view.show_alert('inserire importo valido')
            return
        self._model.costruisci_grafo(threshold)

        # Recupero le informazioni dal Model
        numero_filiali = self._model.get_num_nodes()
        numero_collegamenti = self._model.get_num_edges()
        lista = self._model.get_all_edges()

        # Visualizzo il numero di filiali e collegamenti
        self._view.lista_visualizzazione.controls.append(
            ft.Text(f"Numero filiali: {numero_filiali}")
        )

        self._view.lista_visualizzazione.controls.append(
            ft.Text(f"Numero collegamenti: {numero_collegamenti}")
        )

        # Visualizzo ogni collegamento
        for collegamento in lista:
            filiale1 = collegamento[0]
            filiale2 = collegamento[1]
            peso = collegamento[2]['weight']

            self._view.lista_visualizzazione.controls.append(
                ft.Text(f"{filiale1} - {filiale2}: {peso} €")
            )

        # Aggiorno la View
        self._view.update()