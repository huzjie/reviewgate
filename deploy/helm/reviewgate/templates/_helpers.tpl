{{- define "reviewgate.name" -}}
{{- default .Chart.Name .Values.nameOverride | trunc 63 | trimSuffix "-" -}}
{{- end -}}

{{- define "reviewgate.fullname" -}}
{{- printf "%s-%s" .Release.Name (include "reviewgate.name" .) | trunc 63 | trimSuffix "-" -}}
{{- end -}}
