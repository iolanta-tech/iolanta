{% for group in groups %}
{% if group[0].group_title %}
## {{ group[0].group_title }}
{% endif %}

<div class="grid cards" markdown>

{% for term in group %}
-   {% if term.icon %}<span aria-hidden="true">{{ term.icon | e }}</span> {% endif %}__[{{ term.title }}]({{ term.uri }})__
{% if term.comment %}

    ---

    {{ term.comment | trim }}
{% endif %}

{% endfor %}
</div>

{% endfor %}
