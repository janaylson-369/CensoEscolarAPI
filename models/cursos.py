from marshmallow import Schema, fields


class CursoTecnico:
    def __init__(
        self,
        id=None,
        co_entidade=None,
        id_area_curso_profissional=None,
        no_area_curso_profissional=None,
        co_curso_educ_profissional=None,
        no_curso_educ_profissional=None,
        ativo=True,
        created=None,
    ):
        self.id = id
        self.co_entidade = co_entidade
        self.id_area_curso_profissional = id_area_curso_profissional
        self.no_area_curso_profissional = no_area_curso_profissional
        self.co_curso_educ_profissional = co_curso_educ_profissional
        self.no_curso_educ_profissional = no_curso_educ_profissional
        self.ativo = ativo
        self.created = created


from marshmallow import Schema, fields, validate


class CursoTecnicoSchema(Schema):
    id = fields.Int(dump_only=True)
    co_entidade = fields.Int(
        required=True,
        validate=validate.Range(min=10000000, max=99999999),
    )
    id_area_curso_profissional = fields.Int(
        allow_none=True,
        validate=validate.Range(min=1),
    )
    no_area_curso_profissional = fields.Str(
        allow_none=True,
        validate=validate.Length(min=2, max=255),
    )
    co_curso_educ_profissional = fields.Int(
        allow_none=True,
        validate=validate.Range(min=1),
    )
    no_curso_educ_profissional = fields.Str(
        allow_none=True,
        validate=validate.Length(min=2, max=255),
    )
    ativo = fields.Bool(dump_only=True)
    created = fields.DateTime(dump_only=True)