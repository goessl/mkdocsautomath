"""mkdocsautomath module.

Automatically sets up math.
"""



import mkdocs



__all__ = ('AutoMathConfig', 'AutoMathPlugin')



class AutoMathConfig(mkdocs.config.base.Config):
    ...

class AutoMathPlugin(mkdocs.plugins.BasePlugin[AutoMathConfig]):
    #TODO
    #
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
    
    def on_config(self, config:mkdocs.config.defaults.MkDocsConfig) -> mkdocs.config.defaults.MkDocsConfig:
        #MkDocsConfig: https://github.com/mkdocs/mkdocs/blob/2862536793b3c67d9d83c33e0dd6d50a791928f8/mkdocs/config/defaults.py#L38
        if 'pymdownx.arithmatex' in config.markdown_extensions:
            opts:dict = config.mdx_configs.get('pymdownx.arithmatex') or {}
            if opts.get('generic') is not True:
                raise mkdocs.exceptions.PluginError(
                    'pymdownx.arithmatex is already configured with generic != true. '
                    'Refusing to override user configuration.'
                )
            return config
        config.markdown_extensions.append('pymdownx.arithmatex')
        config.mdx_configs['pymdownx.arithmatex'] = {'generic': True}
        
        ejs:mkdocs.config.config_options.ListOfItems = config.extra_javascript
        if 'javascripts/mathjax.js' not in ejs:
            ejs.append('javascripts/mathjax.js')
        if 'https://unpkg.com/mathjax@3/es5/tex-mml-chtml.js' not in ejs:
            ejs.append('https://unpkg.com/mathjax@3/es5/tex-mml-chtml.js')
        
        return config
    
    
    def on_files(self, files:mkdocs.structure.files.Files, config:mkdocs.config.defaults.MkDocsConfig) -> mkdocs.structure.files.Files:
        files.append(mkdocs.structure.files.File.generated(
            config,
            'docs/javascripts/mathjax.js',
            content = (
                    'window.MathJax = {\n'
                    '  tex: {\n'
                    '    inlineMath: [["\\(", "\\)"]],\n'
                    '    displayMath: [["\\[", "\\]"]],\n'
                    '    processEscapes: true,\n'
                    '    processEnvironments: true\n'
                    '  },\n'
                    '  options: {\n'
                    '    ignoreHtmlClass: ".*|",\n'
                    '    processHtmlClass: "arithmatex"\n'
                    '  }\n'
                    '};\n'
                    '\n'
                    'document$.subscribe(() => {\n'
                    '  MathJax.startup.output.clearCache()\n'
                    '  MathJax.typesetClear()\n'
                    '  MathJax.texReset()\n'
                    '  MathJax.typesetPromise()\n'
                    '})'
            )))
        return files
