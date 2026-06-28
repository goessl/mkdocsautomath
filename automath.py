"""automath module.

Automatically sets up math.
"""



import mkdocs



__all__ = ('AutoMathConfig', 'AutoMathPlugin')



class AutoMathConfig(mkdocs.config.base.Config):
    ...


class AutoMathPlugin(mkdocs.plugins.BasePlugin[AutoMathConfig]):
    #Add to mkdocs.yml
    #
    #markdown_extensions:
    #  - pymdownx.arithmatex:
    #      generic: true
    #extra_javascript:
    #  - javascripts/mathjax.js
    #  - https://unpkg.com/mathjax@3/es5/tex-mml-chtml.js
    #
    #Add to docs/javascripts/mathjax.js
    #
    #window.MathJax = {
    #  tex: {
    #    inlineMath: [["\\(", "\\)"]],
    #    displayMath: [["\\[", "\\]"]],
    #    processEscapes: true,
    #    processEnvironments: true
    #  },
    #  options: {
    #    ignoreHtmlClass: ".*|",
    #    processHtmlClass: "arithmatex"
    #  }
    #};
    #
    #document$.subscribe(() => { 
    #  MathJax.startup.output.clearCache()
    #  MathJax.typesetClear()
    #  MathJax.texReset()
    #  MathJax.typesetPromise()
    #})
    pass
