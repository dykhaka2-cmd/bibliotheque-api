from rest_framework.pagination import PageNumberPagination


class StandardPagination(PageNumberPagination):
    page_size = 10
    page_size_query_param = 'size'
    max_page_size = 100

#Réponses aux questions de réflexion
#Quand utiliser CursorPagination plutôt que PageNumberPagination ?
#Utilisez CursorPagination quand vous avez une grande table (100 000+ lignes) ou un flux temps-réel comme des notifications ou une timeline. Elle est très performante car elle n'exécute pas de COUNT(*) — elle utilise un curseur opaque pour savoir où elle en est. En revanche, vous perdez la navigation arbitraire (impossible d'aller directement à la page 42).
#Quel est le risque de PageNumberPagination sur une table très active ?
#Si des données sont insérées pendant que l'utilisateur navigue, les pages se décalent. Par exemple : vous êtes page 1, 3 nouveaux livres sont ajoutés, vous allez page 2 → vous voyez des doublons car les anciens livres de page 1 ont glissé en page 2. CursorPagination évite ce problème car elle se base sur un point fixe dans le temps.
#Pourquoi SearchFilter est-il différent de DjangoFilterBackend ?
#SearchFilter fait une recherche floue sur plusieurs champs à la fois avec un seul paramètre ?search=mot — il utilise LIKE %mot% en SQL. DjangoFilterBackend fait des filtres précis champ par champ comme ?categorie=roman&disponible=true — chaque paramètre cible un champ exact. Les deux se complètent : l'un pour chercher, l'autre pour filtrer.