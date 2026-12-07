from database.DB_connect import DBConnect
from model.model import Stazione, Tratta

class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """
    #interroga il database per prelevare le stazioni o le tratte dalle tabelle "stazione" e "tratta"
    @staticmethod
    def get_all_stazioni():
        cnx = DBConnect.get_connection()
        result = {}
        if cnx is None:
            print("Errore di connessione al database")
            return result

        cursor = cnx.cursor(dictionary=True)
        query = """SELECT * FROM stazione"""
        cursor.execute(query)

        for row in cursor: #ciclo che scorre tutte le righe restituite dalla query
            stazione = Stazione(
                id=row["id"],
                nome=row["nome"],
                localita=row["localita"],
                altitudine=row["altitudine"],
                binari=row["binari"],
                attiva=row["attiva"]
            )
            result[stazione.id] = stazione #restituisce la stazione appena creata nel dizionario result, usando la sua ID come chiave

        cursor.close()
        cnx.close()
        return result #restituisce dizionario completo

    @staticmethod
    def get_tratte_fino_ad_anno(year: int):
        cnx = DBConnect.get_connection()
        result = [] #lista
        if cnx is None:
            print("Errore di connessione al database")
            return result

        cursor = cnx.cursor(dictionary=True)
        query = """SELECT * FROM tratta WHERE anno <= %s""" #%s è il segnaposto dove in seguito verrà sostituito con un parametro nella exevute(year)
        cursor.execute(query, (year,)) #esegue la query passando la variabile year all'interno di una tupla come parametro del segnaposto
        #serve la virgola per dire che è una tupla  che contiene solo un elemento

        for row in cursor:
            tratta = Tratta(
                id=row["id"],
                id_stazione1=row["id_stazione1"],
                id_stazione2=row["id_stazione2"],
                distanza=row["distanza"],
                tipo=row["tipo"],
                durata=row["durata"],
                anno=row["anno"]
            )
            result.append(tratta)

        cursor.close()
        cnx.close()
        return result


