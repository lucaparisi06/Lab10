from database.dao import DAO
import networkx as nx
from model.collegamenti import Collegamento
from model.filiale import Filiale


class Model:
    def __init__(self):
        self._nodes = None
        self._edges = None
        self.G = nx.Graph()

    def costruisci_grafo(self, threshold):
        """
        Costruisce il grafo (self.G) inserendo tutte le Filiali (i nodi) presenti e filtrando i Collegamenti con
        importo medio per bonifico >= threshold (euro)
        """
        self.G.clear()
        filiali = DAO.get_vertici()
        collegamenti = DAO.get_collegamenti()
        self.G.add_nodes_from(filiali)
        for c in collegamenti:
            filiale1 = c.filiale1
            filiale2 = c.filiale2
            media_importo = c.media_importo
            if media_importo > threshold:
                for f in filiali:
                    if f.id == filiale1:
                        nodo1 = f
                    if f.id == filiale2:
                        nodo2 = f
                self.G.add_edge(nodo1, nodo2, weight = media_importo)



    def get_num_edges(self):
        """
        Restituisce il numero di Collegamenti (edges) del grafo
        :return: numero di edges del grafo
        """
        numero_archi = self.G.number_of_edges()
        return numero_archi


    def get_num_nodes(self):
        """
        Restituisce il numero di Filiali (nodi) del grafo
        :return: numero di nodi del grafo
        """
        numero_nodi = self.G.number_of_nodes()
        return numero_nodi
    def get_all_edges(self):
        """
        Restituisce tutti i Collegamenti (gli edges) con i corrispondenti pesi
        :return: gli edges del grafo con gli attributi (il weight)
        """
        return self.G.edges(data=True)
