//  Written by dev_tooling.RitualGenerator from the records of
//  QtQml/6.12.0/QtQml/private/qqmldirparser_p.h, Qt 6.12.0. Edited by hand
//  on 2026-11-25: added by hand, rituals for functions the generator leaves
//  out: 1. Kept as it is when the generator runs again.
#include <QtQml/private/qtqmlglobal_p.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmldirparser_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmljsdiagnosticmessage_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qtyperevision.h>
#include <QtCore/qlist.h>
#include <QtCore/QList>
#include <QtCore/QString>
#include <QtCore/QMultiHash>

//  void QQmlDirParser::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QQmlDirParser5clearEv(QQmlDirParser *self) {
  self->clear();
}

//  bool QQmlDirParser::parse(const QString &source)
extern "C" Q_DECL_EXPORT
bool ritual_ZN13QQmlDirParser5parseERK7QString(
    QQmlDirParser *self,
    const QString *source) {
  return self->parse(*source);
}

//  void QQmlDirParser::disambiguateFileSelectors()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QQmlDirParser25disambiguateFileSelectorsEv(
    QQmlDirParser *self) {
  self->disambiguateFileSelectors();
}

//  bool QQmlDirParser::hasError() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QQmlDirParser8hasErrorEv(const QQmlDirParser *self) {
  return self->hasError();
}

//  void QQmlDirParser::setError(const QQmlJS::DiagnosticMessage &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QQmlDirParser8setErrorERKN6QQmlJS17DiagnosticMessageE(
    QQmlDirParser *self,
    const QQmlJS::DiagnosticMessage *a0) {
  self->setError(*a0);
}

//  QList<QQmlJS::DiagnosticMessage> QQmlDirParser::errors(const QString
//      &uri) const
extern "C" Q_DECL_EXPORT
QList<QQmlJS::DiagnosticMessage> *ritual_ZNK13QQmlDirParser6errorsERK7QString(
    const QQmlDirParser *self,
    const QString *uri) {
  return new QList<QQmlJS::DiagnosticMessage>(self->errors(*uri));
}

//  bool QQmlDirParser::hasTypeNamespace() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QQmlDirParser16hasTypeNamespaceEv(
    const QQmlDirParser *self) {
  return self->hasTypeNamespace();
}

//  QString QQmlDirParser::typeNamespace() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK13QQmlDirParser13typeNamespaceEv(
    const QQmlDirParser *self) {
  return new QString(self->typeNamespace());
}

//  void QQmlDirParser::setTypeNamespace(const QString &s)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QQmlDirParser16setTypeNamespaceERK7QString(
    QQmlDirParser *self,
    const QString *s) {
  self->setTypeNamespace(*s);
}

//  void QQmlDirParser::checkNonRelative(const char *item, const QString
//      &typeName, const QString &fileName)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QQmlDirParser16checkNonRelativeEPKcRK7QStringS4_(
    const char *item,
    const QString *typeName,
    const QString *fileName) {
  QQmlDirParser::checkNonRelative(item, *typeName, *fileName);
}

//  QMultiHash<QString, Component> QQmlDirParser::components() const
extern "C" Q_DECL_EXPORT
QMultiHash<QString, QQmlDirParser::Component> *ritual_ZNK13QQmlDirParser10componentsEv(
    const QQmlDirParser *self) {
  return new QMultiHash<QString, QQmlDirParser::Component>(
      self->components());
}

//  QList<Import> QQmlDirParser::dependencies() const
extern "C" Q_DECL_EXPORT
QList<QQmlDirParser::Import> *ritual_ZNK13QQmlDirParser12dependenciesEv(
    const QQmlDirParser *self) {
  return new QList<QQmlDirParser::Import>(self->dependencies());
}

//  QList<Import> QQmlDirParser::imports() const
extern "C" Q_DECL_EXPORT
QList<QQmlDirParser::Import> *ritual_ZNK13QQmlDirParser7importsEv(
    const QQmlDirParser *self) {
  return new QList<QQmlDirParser::Import>(self->imports());
}

//  QList<Script> QQmlDirParser::scripts() const
extern "C" Q_DECL_EXPORT
QList<QQmlDirParser::Script> *ritual_ZNK13QQmlDirParser7scriptsEv(
    const QQmlDirParser *self) {
  return new QList<QQmlDirParser::Script>(self->scripts());
}

//  QList<Plugin> QQmlDirParser::plugins() const
extern "C" Q_DECL_EXPORT
QList<QQmlDirParser::Plugin> *ritual_ZNK13QQmlDirParser7pluginsEv(
    const QQmlDirParser *self) {
  return new QList<QQmlDirParser::Plugin>(self->plugins());
}

//  bool QQmlDirParser::designerSupported() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QQmlDirParser17designerSupportedEv(
    const QQmlDirParser *self) {
  return self->designerSupported();
}

//  bool QQmlDirParser::isStaticModule() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QQmlDirParser14isStaticModuleEv(const QQmlDirParser *self) {
  return self->isStaticModule();
}

//  bool QQmlDirParser::isSystemModule() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QQmlDirParser14isSystemModuleEv(const QQmlDirParser *self) {
  return self->isSystemModule();
}

//  QStringList QQmlDirParser::typeInfos() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK13QQmlDirParser9typeInfosEv(
    const QQmlDirParser *self) {
  return new QList<QString>(self->typeInfos());
}

//  QStringList QQmlDirParser::classNames() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK13QQmlDirParser10classNamesEv(
    const QQmlDirParser *self) {
  return new QList<QString>(self->classNames());
}

//  QString QQmlDirParser::preferredPath() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK13QQmlDirParser13preferredPathEv(
    const QQmlDirParser *self) {
  return new QString(self->preferredPath());
}

//  QString QQmlDirParser::linkTarget() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK13QQmlDirParser10linkTargetEv(const QQmlDirParser *self) {
  return new QString(self->linkTarget());
}

//  void QQmlDirParser::reportError(quint16 line, quint16 column, const
//      QString &message)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QQmlDirParser11reportErrorEttRK7QString(
    QQmlDirParser *self,
    quint16 line,
    quint16 column,
    const QString *message) {
  self->reportError(line, column, *message);
}

//  void QQmlDirParser::insertComponentOrScript(const QString &name, const
//      QString &fileName, QTypeRevision version)
extern "C" Q_DECL_EXPORT
void ritual_ZN13QQmlDirParser23insertComponentOrScriptERK7QStringS2_13QTypeRevision(
    QQmlDirParser *self,
    const QString *name,
    const QString *fileName,
    const QTypeRevision *version) {
  self->insertComponentOrScript(*name, *fileName, *version);
}

//  QQmlDirParser::~QQmlDirParser()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QQmlDirParserD1Ev(QQmlDirParser *self) {
  delete self;
}

//  a QList<QQmlJS::DiagnosticMessage> a ritual of QQmlDirParser gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QQmlDirParser__QList_QQmlJS_DiagnosticMessage(
    QList<QQmlJS::DiagnosticMessage> *self) {
  delete self;
}

//  a QMultiHash<QString, QQmlDirParser::Component> a ritual of QQmlDirParser
//      gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QQmlDirParser__QMultiHash_QString_QQmlDirParser_Component(
    QMultiHash<QString, QQmlDirParser::Component> *self) {
  delete self;
}

//  a QList<QQmlDirParser::Import> a ritual of QQmlDirParser gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QQmlDirParser__QList_QQmlDirParser_Import(
    QList<QQmlDirParser::Import> *self) {
  delete self;
}

//  a QList<QQmlDirParser::Script> a ritual of QQmlDirParser gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QQmlDirParser__QList_QQmlDirParser_Script(
    QList<QQmlDirParser::Script> *self) {
  delete self;
}

//  a QList<QQmlDirParser::Plugin> a ritual of QQmlDirParser gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QQmlDirParser__QList_QQmlDirParser_Plugin(
    QList<QQmlDirParser::Plugin> *self) {
  delete self;
}

//  QString QQmlDirParser::scanQuotedWord(const QChar *&ch, quint16
//      lineNumber, quint16 columnNumber)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN13QQmlDirParser14scanQuotedWordERPK5QChartt(
    QQmlDirParser *self,
    const QChar **ch,
    quint16 lineNumber,
    quint16 columnNumber) {
  return new QString(
      self->scanQuotedWord(*ch, lineNumber, columnNumber));
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlDirParser::QQmlDirParser()
extern "C" Q_DECL_EXPORT
QQmlDirParser *ritual_ZN13QQmlDirParserC1Ev() {
  return new QQmlDirParser();
}

//  QQmlDirParser::QQmlDirParser(const QQmlDirParser &other)
extern "C" Q_DECL_EXPORT
QQmlDirParser *ritual_ZN13QQmlDirParserC1ERKS_(const QQmlDirParser *other) {
  return new QQmlDirParser(*other);
}

//  reads the data member QList<QQmlJS::DiagnosticMessage>
//      QQmlDirParser::_errors
extern "C" Q_DECL_EXPORT
QList<QQmlJS::DiagnosticMessage> *ritual_get_13QQmlDirParser7_errors(
    QQmlDirParser *self) {
  return &self->_errors;
}

//  writes the data member QList<QQmlJS::DiagnosticMessage>
//      QQmlDirParser::_errors
extern "C" Q_DECL_EXPORT
void ritual_set_13QQmlDirParser7_errors(
    QQmlDirParser *self,
    const QList<QQmlJS::DiagnosticMessage> *value) {
  self->_errors = *value;
}

//  reads the data member QString QQmlDirParser::_typeNamespace
extern "C" Q_DECL_EXPORT
QString *ritual_get_13QQmlDirParser14_typeNamespace(QQmlDirParser *self) {
  return new QString(self->_typeNamespace);
}

//  writes the data member QString QQmlDirParser::_typeNamespace
extern "C" Q_DECL_EXPORT
void ritual_set_13QQmlDirParser14_typeNamespace(
    QQmlDirParser *self,
    const QString *value) {
  self->_typeNamespace = *value;
}

//  reads the data member QString QQmlDirParser::_preferredPath
extern "C" Q_DECL_EXPORT
QString *ritual_get_13QQmlDirParser14_preferredPath(QQmlDirParser *self) {
  return new QString(self->_preferredPath);
}

//  writes the data member QString QQmlDirParser::_preferredPath
extern "C" Q_DECL_EXPORT
void ritual_set_13QQmlDirParser14_preferredPath(
    QQmlDirParser *self,
    const QString *value) {
  self->_preferredPath = *value;
}

//  reads the data member QList<Import> QQmlDirParser::_dependencies
extern "C" Q_DECL_EXPORT
QList<QQmlDirParser::Import> *ritual_get_13QQmlDirParser13_dependencies(
    QQmlDirParser *self) {
  return &self->_dependencies;
}

//  writes the data member QList<Import> QQmlDirParser::_dependencies
extern "C" Q_DECL_EXPORT
void ritual_set_13QQmlDirParser13_dependencies(
    QQmlDirParser *self,
    const QList<QQmlDirParser::Import> *value) {
  self->_dependencies = *value;
}

//  reads the data member QList<Import> QQmlDirParser::_imports
extern "C" Q_DECL_EXPORT
QList<QQmlDirParser::Import> *ritual_get_13QQmlDirParser8_imports(
    QQmlDirParser *self) {
  return &self->_imports;
}

//  writes the data member QList<Import> QQmlDirParser::_imports
extern "C" Q_DECL_EXPORT
void ritual_set_13QQmlDirParser8_imports(
    QQmlDirParser *self,
    const QList<QQmlDirParser::Import> *value) {
  self->_imports = *value;
}

//  reads the data member QList<Script> QQmlDirParser::_scripts
extern "C" Q_DECL_EXPORT
QList<QQmlDirParser::Script> *ritual_get_13QQmlDirParser8_scripts(
    QQmlDirParser *self) {
  return &self->_scripts;
}

//  writes the data member QList<Script> QQmlDirParser::_scripts
extern "C" Q_DECL_EXPORT
void ritual_set_13QQmlDirParser8_scripts(
    QQmlDirParser *self,
    const QList<QQmlDirParser::Script> *value) {
  self->_scripts = *value;
}

//  reads the data member QList<Plugin> QQmlDirParser::_plugins
extern "C" Q_DECL_EXPORT
QList<QQmlDirParser::Plugin> *ritual_get_13QQmlDirParser8_plugins(
    QQmlDirParser *self) {
  return &self->_plugins;
}

//  writes the data member QList<Plugin> QQmlDirParser::_plugins
extern "C" Q_DECL_EXPORT
void ritual_set_13QQmlDirParser8_plugins(
    QQmlDirParser *self,
    const QList<QQmlDirParser::Plugin> *value) {
  self->_plugins = *value;
}

//  reads the data member bool QQmlDirParser::_designerSupported
extern "C" Q_DECL_EXPORT
bool ritual_get_13QQmlDirParser18_designerSupported(QQmlDirParser *self) {
  return self->_designerSupported;
}

//  writes the data member bool QQmlDirParser::_designerSupported
extern "C" Q_DECL_EXPORT
void ritual_set_13QQmlDirParser18_designerSupported(
    QQmlDirParser *self,
    bool value) {
  self->_designerSupported = value;
}

//  reads the data member bool QQmlDirParser::_isStaticModule
extern "C" Q_DECL_EXPORT
bool ritual_get_13QQmlDirParser15_isStaticModule(QQmlDirParser *self) {
  return self->_isStaticModule;
}

//  writes the data member bool QQmlDirParser::_isStaticModule
extern "C" Q_DECL_EXPORT
void ritual_set_13QQmlDirParser15_isStaticModule(
    QQmlDirParser *self,
    bool value) {
  self->_isStaticModule = value;
}

//  reads the data member bool QQmlDirParser::_isSystemModule
extern "C" Q_DECL_EXPORT
bool ritual_get_13QQmlDirParser15_isSystemModule(QQmlDirParser *self) {
  return self->_isSystemModule;
}

//  writes the data member bool QQmlDirParser::_isSystemModule
extern "C" Q_DECL_EXPORT
void ritual_set_13QQmlDirParser15_isSystemModule(
    QQmlDirParser *self,
    bool value) {
  self->_isSystemModule = value;
}

//  reads the data member QStringList QQmlDirParser::_typeInfos
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_13QQmlDirParser10_typeInfos(QQmlDirParser *self) {
  return &self->_typeInfos;
}

//  writes the data member QStringList QQmlDirParser::_typeInfos
extern "C" Q_DECL_EXPORT
void ritual_set_13QQmlDirParser10_typeInfos(
    QQmlDirParser *self,
    const QList<QString> *value) {
  self->_typeInfos = *value;
}

//  reads the data member QStringList QQmlDirParser::_classNames
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_13QQmlDirParser11_classNames(
    QQmlDirParser *self) {
  return &self->_classNames;
}

//  writes the data member QStringList QQmlDirParser::_classNames
extern "C" Q_DECL_EXPORT
void ritual_set_13QQmlDirParser11_classNames(
    QQmlDirParser *self,
    const QList<QString> *value) {
  self->_classNames = *value;
}

//  reads the data member QString QQmlDirParser::_linkTarget
extern "C" Q_DECL_EXPORT
QString *ritual_get_13QQmlDirParser11_linkTarget(QQmlDirParser *self) {
  return new QString(self->_linkTarget);
}

//  writes the data member QString QQmlDirParser::_linkTarget
extern "C" Q_DECL_EXPORT
void ritual_set_13QQmlDirParser11_linkTarget(
    QQmlDirParser *self,
    const QString *value) {
  self->_linkTarget = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlDirParser, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlDirParser() {
  return new QMetaType(QMetaType::fromType<QQmlDirParser>());
}
