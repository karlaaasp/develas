from django.contrib import admin

from vagas.models import Area, Assinante, Empresa, Materia, Mentora, Vaga

# Textos do painel da coordenação
admin.site.site_header = "Coordenação DevElas"
admin.site.site_title = "Coordenação DevElas"
admin.site.index_title = "Painel da coordenação"


@admin.register(Area)
class AreaAdmin(admin.ModelAdmin):
    search_fields = ["nome"]


@admin.register(Empresa)
class EmpresaAdmin(admin.ModelAdmin):
    list_display = ["nome", "site"]
    search_fields = ["nome"]


@admin.register(Vaga)
class VagaAdmin(admin.ModelAdmin):
    list_display = ["titulo", "empresa", "modalidade", "nivel", "prazo", "aberta"]
    list_filter = ["modalidade", "nivel", "area"]
    search_fields = ["titulo", "empresa__nome", "skills"]
    date_hierarchy = "prazo"

    @admin.display(boolean=True, description="aberta")
    def aberta(self, vaga):
        return vaga.esta_aberta()


@admin.register(Mentora)
class MentoraAdmin(admin.ModelAdmin):
    list_display = ["nome", "area", "cargo", "selo", "disponivel", "publicada"]
    list_editable = ["disponivel"]
    list_filter = ["publicada", "disponivel", "area"]
    search_fields = ["nome", "cargo", "empresa"]
    actions = ["publicar", "tirar_do_site"]
    fieldsets = [
        ("Quem é", {
            "fields": ["nome", "area", "cargo", "empresa", "anos_de_experiencia"],
        }),
        ("O que aparece no site", {
            "fields": ["bio", "linkedin", "disponivel"],
        }),
        ("Publicação", {
            "fields": ["publicada"],
        }),
    ]

    @admin.display(description="selo")
    def selo(self, mentora):
        return mentora.selo()

    @admin.action(description="Publicar no site", permissions=["change"])
    def publicar(self, request, queryset):
        total = queryset.update(publicada=True)
        self.message_user(request, f"{total} mentora(s) publicada(s) no site.")

    @admin.action(description="Tirar do site", permissions=["change"])
    def tirar_do_site(self, request, queryset):
        total = queryset.update(publicada=False)
        self.message_user(request, f"{total} mentora(s) fora do site.")

@admin.register(Materia)
class MateriaAdmin(admin.ModelAdmin):
    list_display = ["titulo", "categoria", "autora", "publicada"]
    list_editable = ["publicada"]
    list_filter = ["categoria", "publicada"]
    search_fields = ["titulo", "resumo", "texto", "autora"]
    actions = ["publicar", "tirar_do_site"]
    fieldsets = [
        ("A matéria", {
            "fields": ["titulo", "categoria", "resumo", "texto", "autora"],
        }),
        ("Publicação", {
            "fields": ["publicada"],
        }),
    ]

    @admin.action(description="Publicar no site", permissions=["change"])
    def publicar(self, request, queryset):
        total = queryset.update(publicada=True)
        self.message_user(request, f"{total} matéria(s) publicada(s) no site.")

    @admin.action(description="Tirar do site", permissions=["change"])
    def tirar_do_site(self, request, queryset):
        total = queryset.update(publicada=False)
        self.message_user(request, f"{total} matéria(s) fora do site.")


@admin.register(Assinante)
class AssinanteAdmin(admin.ModelAdmin):
    list_display = ["email", "inscrita_em"]
    search_fields = ["email"]
    readonly_fields = ["inscrita_em"]
