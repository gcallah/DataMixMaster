
import html

from source.data_set import DataSet


def to_html(ds: DataSet, page=True):
    ret = ds.data.to_html()
    if page:
        txt = html.escape(ds.name)
        ret = _header(level=1, txt=txt) + ret

        ret = _tag('html', ret)

    return ret


def _header(level: int, txt: str):
    return _tag(tag=f'h{level}',
                txt=txt)


def _tag(tag, txt):
    """
    Surrounds txt with a tag.

    <tag>txt</tag>

    """
    return f'<{tag}>{txt}</{tag}>'
