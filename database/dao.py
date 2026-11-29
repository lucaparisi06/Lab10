from database.DB_connect import DBConnect
from model.filiale import Filiale
from model.collegamenti import Collegamento
class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """
    @staticmethod
    def get_collegamenti():
        cnx = DBConnect.get_connection()
        try:
            cursor = cnx.cursor(dictionary=True)
            try:
                query = '''SELECT
                                LEAST(id_filiale_origine, id_filiale_destinazione) AS filiale1,
                                GREATEST(id_filiale_origine, id_filiale_destinazione) AS filiale2,
                                SUM(importo) / COUNT(*) AS media_importo,
                                COUNT(*) AS numero_bonifici
                            FROM bonifico
                            GROUP BY
                                    LEAST(id_filiale_origine, id_filiale_destinazione),
                                    GREATEST(id_filiale_origine, id_filiale_destinazione);'''
                cursor.execute(query)
                risultato = []
                for r in cursor:
                    collegamento = Collegamento(r['filiale1'], r['filiale2'], r['media_importo'], r['numero_bonifici'])
                    risultato.append(collegamento)
                return risultato
            finally:
                cursor.close()
        finally: cnx.close()
    @staticmethod
    def get_vertici():
        cnx = DBConnect.get_connection()
        try:
            cursor = cnx.cursor(dictionary=True)
            try:
                query = '''SELECT   id,
                                    codice,
                                    nome,
                                    citta,
                                    provincia,
                                    latitudine,
                                    longitudine
                            FROM filiale'''
                cursor.execute(query)
                risultato = []
                for r in cursor:
                    vertice = Filiale(r['id'], r['codice'], r['nome'], r['citta'], r['provincia'], r['latitudine'], r['longitudine'])
                    risultato.append(vertice)
                return risultato
            finally:
                cursor.close()
        finally:
            cnx.close()