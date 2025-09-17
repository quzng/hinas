import django_filters
from app.action_guide.models import ActionGuide
from django.db.models import Q

class ActionGuideFilter(django_filters.FilterSet):
    machine = django_filters.CharFilter(method="filter_by_machine")
    from_time = django_filters.DateTimeFilter(field_name="from_time", lookup_expr="gte")
    to_time = django_filters.DateTimeFilter(field_name="to_time", lookup_expr="lte")
    is_resolved = django_filters.BooleanFilter(field_name="is_resolved")
    keyword = django_filters.CharFilter(method="filter_by_keyword")
    tag_condition = django_filters.CharFilter(method="filter_tag_condition")

    def filter_by_machine(self, queryset, name, value):
        return queryset.filter(machine__in=value.split(","))

    def filter_by_keyword(self, queryset, name, value):
        return queryset.filter(
            Q(alarm_code__icontains=value) | Q(description__icontains=value)
        )

    def filter_tag_condition(self, queryset, name, value):
        condition_list = [cond.strip() for cond in value.split(",") if cond.strip()]
        if not condition_list:
            return queryset

        return queryset.filter(conditions__overlap=condition_list)

class ActionGuideCommentFilter(django_filters.FilterSet):
    action_guide = django_filters.NumberFilter(field_name="action_guide", lookup_expr="id")
    from_time = django_filters.DateTimeFilter(field_name="created_at", lookup_expr="gte")
    to_time = django_filters.DateTimeFilter(field_name="created_at", lookup_expr="lte")
