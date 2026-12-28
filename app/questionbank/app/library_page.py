"""The look that the Facts cards and the earlier ladder menu share.

Role: present · Part of: questionbank/app · Pure

    CSS                 its colours, headings and grids
    tier_marks(tier)    F, H or both

The Library itself is home_page.py.
"""

from . import library_data


# ---- Settings (editable) -----------------------------------------------

CSS = """
body{
    background:#fffef8!important;
    margin:0!important;
    padding:0!important;
}
.qbl{
    --paper:#fffef8;
    --pine:#134b3f;
    --ink:#203f36;
    --sub:#63786e;
    --warm:#a4482d;
    --edge:#d2dfd4;
    --wash:#edf3e9;
    color-scheme:light;
    background:var(--paper);
    color:var(--ink);
    font:15px/1.35 -apple-system,system-ui,sans-serif;
    padding:15px 11px 50px;
    max-width:880px;
    margin:auto;
}
.qbl,.qbl *{box-sizing:border-box}
.qbl h1,.qbl h2,.qbl p{margin:0}
.qbl h1{
    font:normal 28px/1.15 Georgia,serif;
    color:var(--pine);
}
.qbl .eyebrow{
    font-size:10px;
    font-weight:800;
    letter-spacing:2px;
    text-transform:uppercase;
    color:var(--warm);
    margin-bottom:6px;
}
.qbl .subtitle{
    font-size:13px;color:var(--sub);
    margin:5px 0 13px;
}
.qbl .searchbox{
    margin:10px 0 15px;
}
.qbl input.ek-input{
    background:#f0f3eb!important;
    color:var(--ink)!important;
    border:1px solid var(--edge)!important;
    border-radius:11px!important;
    padding:11px 12px!important;
    font-size:16px!important;
    width:100%!important;
    -webkit-text-fill-color:var(--ink)!important;
}
.qbl .section-title{
    display:flex;align-items:center;
    gap:8px;margin:20px 0 9px;
}
.qbl .section-title h2{
    font:normal 21px Georgia,serif;
    color:var(--pine);flex:1;
}
.qbl .subtle{
    font-size:12px;color:var(--sub);
}
.qbl .book-grid{
    display:grid;
    grid-template-columns:repeat(2,minmax(0,1fr));
    gap:9px;
}
.qbl .search-grid{align-items:start}
.qbl .book{
    position:relative;
    background:#fffefa;
    border:1px solid var(--edge);
    border-radius:12px;
    overflow:hidden;
}
.qbl .book-main{cursor:pointer;min-height:100%}
.qbl .search-grid .book-main{min-height:0}
.qbl .book-main:active{background:#edf3e9}
.qbl .book-art{
    display:flex;
    align-items:center;
    justify-content:center;
    height:83px;
    padding:5px 9px;
}
.qbl .book-art svg{
    display:block;width:100%;height:100%;
    pointer-events:none;
}
.qbl .book-label{padding:9px 10px 11px}
.qbl .book-name{
    color:var(--pine);
    font-size:14px;
    font-weight:650;
    line-height:1.25;
    overflow-wrap:anywhere;
}
.qbl .book-info{
    font-size:11.5px;
    color:var(--sub);
    margin-top:5px;
    line-height:1.35;
    font-variant-numeric:tabular-nums;
}
.qbl .tier{
    display:inline-block;min-width:16px;padding:0 3px;margin-right:4px;
    border:1px solid var(--pine);border-radius:4px;color:var(--pine);
    font-size:10.5px;font-weight:700;line-height:1.35;text-align:center;
}
.qbl .tier.higher{
    background:var(--warm);border-color:var(--warm);color:#fffef8;
}
.qbl .tiers{display:flex;gap:6px;margin:0 0 4px}
.qbl .tiers span{
    flex:1;text-align:center;padding:9px 4px;border-radius:9px;
    background:var(--wash);color:var(--pine);font-size:13.5px;
    font-weight:600;cursor:pointer;border:1px solid transparent;
}
.qbl .tiers .chosen{
    background:var(--paper);border-color:var(--warm);color:var(--warm);
}
.qbl .facts-link{
    display:flex;align-items:center;gap:10px;margin:0 0 12px;
    padding:12px 14px;border-radius:12px;background:var(--pine);
    color:#fffef8;cursor:pointer;
}
.qbl .facts-link:active{background:#0e3a30}
.qbl .facts-link b{font:normal 19px Georgia,serif;display:block}
.qbl .facts-link small{color:#c9dcd2;font-size:12.5px}
.qbl .facts-link i{
    margin-left:auto;font-style:normal;font-size:24px;color:#c9dcd2;
}
.qbl .bookmark{
    display:flex;
    position:absolute;
    top:0;right:0;
    width:35px;height:35px;
    justify-content:center;
    align-items:center;
    color:#648476;
    font-size:21px;
    cursor:pointer;
    line-height:1;
}
.qbl .bookmark.chosen{color:var(--warm)}
.qbl .family{
    border-top:1px solid var(--edge);
}
.qbl .family:last-child{border-bottom:1px solid var(--edge)}
.qbl .family>summary{
    display:flex;align-items:center;
    gap:11px;padding:12px 2px;
    cursor:pointer;list-style:none;
}
.qbl summary::-webkit-details-marker{display:none}
.qbl .family>summary:after{
    content:"›";color:#6c9281;
    font-size:25px;line-height:1;
    width:19px;text-align:center;
}
.qbl .family[open]>summary:after{transform:rotate(90deg)}
.qbl .family-title{
    font:normal 20px Georgia,serif;
    color:var(--pine);flex:1;
}
.qbl .family-icon{
    display:flex;align-items:center;justify-content:center;
    border-radius:10px;width:57px;height:45px;
}
.qbl .family-icon svg{width:53px;height:40px;pointer-events:none}
.qbl .family-count{
    font:600 12px -apple-system,sans-serif;
    color:var(--sub);
}
.qbl .family>.book-grid{padding:0 0 15px}
.qbl .recent{
    display:flex;align-items:center;
    gap:10px;padding:8px 0;
    border-top:1px solid #e2e9df;
    cursor:pointer;
}
.qbl .recent-name{
    flex:1;font-size:14px;
    font-weight:600;color:var(--pine);
}
.qbl .recent-arrow{color:#7a9b8b;font-size:21px}
.qbl .empty{
    font-size:14px;color:var(--sub);
    padding:12px 0;
}
.qbl .clear{
    color:var(--warm);
    font-weight:600;
    cursor:pointer;
    padding:6px;
}
.qbl .stage-match{
    display:block;color:var(--pine);background:#edf3e9;
    font-size:13px;line-height:1.35;padding:10px;
    min-height:44px;box-sizing:border-box;cursor:pointer;
    border-top:1px solid var(--edge);overflow-wrap:anywhere;
}
.qbl .stage-match b{display:block;color:var(--warm)}
.qbl .stage-match:active{background:#dbe9dc}
.qbl .more-stages summary{
    cursor:pointer;color:var(--pine);font-size:13px;padding:12px 10px;
}
.qbl .family-tools{
    display:flex;gap:9px;
    margin:0 0 9px;
}
.qbl .small-action{
    color:var(--pine);font-size:12px;
    font-weight:600;cursor:pointer;
    padding:7px 10px;background:var(--wash);
    border-radius:8px;
}
@media(min-width:520px){
    .qbl .book-grid{grid-template-columns:repeat(3,minmax(0,1fr))}
    .qbl .book-art{height:100px}
}
@media(min-width:760px){
    .qbl .book-grid{grid-template-columns:repeat(4,minmax(0,1fr))}
}
"""


# ---- Shared marks ------------------------------------------------------

def tier_marks(tier):
    """F, H or both, from a row's tier such as 'Foundation + Higher'."""
    return "".join(
        '<span class="tier %s">%s</span>' % (name.lower(), name[0])
        for name in library_data.TIERS[1:] if name in tier)
