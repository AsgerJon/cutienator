//  Written by hand on 2026-11-25 from
//  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljsscope_p.h, Qt 6.12.0,
//  from Qt's source. Kept as it is when the generator runs again.
//  Not written: 'nonCompositeBaseRevision' and 'findType', which take or
//  give 'QQmlJS::ImportedScope<...>', a template (the generator wrote
//  its name without the namespace 'QQmlJS', which the compiler refused),
//  and every other function taking or giving a 'ConstPtr', a template.
#include <QtCore/private/qglobal_p.h>
#include <QtQmlCompiler/QtQmlCompiler>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlCompiler/private/qqmljsscope_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlCompiler/private/qqmljsmetatypes_p.h>
#include <QtQmlCompiler/private/qqmljsannotation_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qanystringview.h>
#include <QtCore/qtyperevision.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmljssourcelocation_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qlist.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  void QQmlJSScope::insertJSIdentifier(const QString &name, const
//      JavaScriptIdentifier &identifier)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQmlJSScope18insertJSIdentifierERK7QStringRKNS_20JavaScriptIdentifierE(
    QQmlJSScope *self,
    const QString *name,
    const QQmlJSScope::JavaScriptIdentifier *identifier) {
  self->insertJSIdentifier(*name, *identifier);
}

//  ScopeType QQmlJSScope::scopeType() const
extern "C" Q_DECL_EXPORT
QQmlJSScope::ScopeType ritual_ZNK11QQmlJSScope9scopeTypeEv(
    const QQmlJSScope *self) {
  return self->scopeType();
}

//  void QQmlJSScope::setScopeType(ScopeType type)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQmlJSScope12setScopeTypeEN6QQmlSA9ScopeTypeE(
    QQmlJSScope *self,
    QQmlJSScope::ScopeType type) {
  self->setScopeType(type);
}

//  void QQmlJSScope::addOwnMethod(const QQmlJSMetaMethod &method)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQmlJSScope12addOwnMethodERK16QQmlJSMetaMethod(
    QQmlJSScope *self,
    const QQmlJSMetaMethod *method) {
  self->addOwnMethod(*method);
}

//  QList<QQmlJSMetaMethod> QQmlJSScope::ownMethods(const QString &name)
//      const
extern "C" Q_DECL_EXPORT
QList<QQmlJSMetaMethod> *ritual_ZNK11QQmlJSScope10ownMethodsERK7QString(
    const QQmlJSScope *self,
    const QString *name) {
  return new QList<QQmlJSMetaMethod>(self->ownMethods(*name));
}

//  bool QQmlJSScope::hasOwnMethod(const QString &name) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QQmlJSScope12hasOwnMethodERK7QString(
    const QQmlJSScope *self,
    const QString *name) {
  return self->hasOwnMethod(*name);
}

//  bool QQmlJSScope::hasMethod(const QString &name) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QQmlJSScope9hasMethodERK7QString(
    const QQmlJSScope *self,
    const QString *name) {
  return self->hasMethod(*name);
}

//  QHash<QString, QQmlJSMetaMethod> QQmlJSScope::methods() const
extern "C" Q_DECL_EXPORT
QHash<QString, QQmlJSMetaMethod> *ritual_ZNK11QQmlJSScope7methodsEv(
    const QQmlJSScope *self) {
  return new QHash<QString, QQmlJSMetaMethod>(self->methods());
}

//  QList<QQmlJSMetaMethod> QQmlJSScope::methods(const QString &name) const
extern "C" Q_DECL_EXPORT
QList<QQmlJSMetaMethod> *ritual_ZNK11QQmlJSScope7methodsERK7QString(
    const QQmlJSScope *self,
    const QString *name) {
  return new QList<QQmlJSMetaMethod>(self->methods(*name));
}

//  QList<QQmlJSMetaMethod> QQmlJSScope::methods(const QString &name,
//      QQmlJSMetaMethodType type) const
extern "C" Q_DECL_EXPORT
QList<QQmlJSMetaMethod> *ritual_ZNK11QQmlJSScope7methodsERK7QStringN6QQmlSA10MethodTypeE(
    const QQmlJSScope *self,
    const QString *name,
    QQmlJSMetaMethodType type) {
  return new QList<QQmlJSMetaMethod>(self->methods(*name, type));
}

//  void QQmlJSScope::addOwnEnumeration(const QQmlJSMetaEnum &enumeration)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQmlJSScope17addOwnEnumerationERK14QQmlJSMetaEnum(
    QQmlJSScope *self,
    const QQmlJSMetaEnum *enumeration) {
  self->addOwnEnumeration(*enumeration);
}

//  QHash<QString, QQmlJSMetaEnum> QQmlJSScope::ownEnumerations() const
extern "C" Q_DECL_EXPORT
QHash<QString, QQmlJSMetaEnum> *ritual_ZNK11QQmlJSScope15ownEnumerationsEv(
    const QQmlJSScope *self) {
  return new QHash<QString, QQmlJSMetaEnum>(self->ownEnumerations());
}

//  QQmlJSMetaEnum QQmlJSScope::ownEnumeration(const QString &name) const
extern "C" Q_DECL_EXPORT
QQmlJSMetaEnum *ritual_ZNK11QQmlJSScope14ownEnumerationERK7QString(
    const QQmlJSScope *self,
    const QString *name) {
  return new QQmlJSMetaEnum(self->ownEnumeration(*name));
}

//  bool QQmlJSScope::hasOwnEnumeration(const QString &name) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QQmlJSScope17hasOwnEnumerationERK7QString(
    const QQmlJSScope *self,
    const QString *name) {
  return self->hasOwnEnumeration(*name);
}

//  bool QQmlJSScope::hasEnumeration(const QString &name) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QQmlJSScope14hasEnumerationERK7QString(
    const QQmlJSScope *self,
    const QString *name) {
  return self->hasEnumeration(*name);
}

//  bool QQmlJSScope::hasEnumerationKey(const QString &name) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QQmlJSScope17hasEnumerationKeyERK7QString(
    const QQmlJSScope *self,
    const QString *name) {
  return self->hasEnumerationKey(*name);
}

//  bool QQmlJSScope::hasOwnEnumerationKey(const QString &name) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QQmlJSScope20hasOwnEnumerationKeyERK7QString(
    const QQmlJSScope *self,
    const QString *name) {
  return self->hasOwnEnumerationKey(*name);
}

//  QQmlJSMetaEnum QQmlJSScope::enumeration(const QString &name) const
extern "C" Q_DECL_EXPORT
QQmlJSMetaEnum *ritual_ZNK11QQmlJSScope11enumerationERK7QString(
    const QQmlJSScope *self,
    const QString *name) {
  return new QQmlJSMetaEnum(self->enumeration(*name));
}

//  QHash<QString, QQmlJSMetaEnum> QQmlJSScope::enumerations() const
extern "C" Q_DECL_EXPORT
QHash<QString, QQmlJSMetaEnum> *ritual_ZNK11QQmlJSScope12enumerationsEv(
    const QQmlJSScope *self) {
  return new QHash<QString, QQmlJSMetaEnum>(self->enumerations());
}

//  void QQmlJSScope::setAnnotations(const QList<QQmlJSAnnotation>
//      &annotations)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQmlJSScope14setAnnotationsERK5QListI16QQmlJSAnnotationE(
    QQmlJSScope *self,
    const QList<QQmlJSAnnotation> *annotations) {
  self->setAnnotations(*annotations);
}

//  const QList<QQmlJSAnnotation> &QQmlJSScope::annotations() const
extern "C" Q_DECL_EXPORT
QList<QQmlJSAnnotation> *ritual_ZNK11QQmlJSScope11annotationsEv(
    const QQmlJSScope *self) {
  return new QList<QQmlJSAnnotation>(self->annotations());
}

//  QString QQmlJSScope::filePath() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK11QQmlJSScope8filePathEv(const QQmlJSScope *self) {
  return new QString(self->filePath());
}

//  void QQmlJSScope::setFilePath(const QString &file)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQmlJSScope11setFilePathERK7QString(
    QQmlJSScope *self,
    const QString *file) {
  self->setFilePath(*file);
}

//  quint32 QQmlJSScope::lineNumber() const
extern "C" Q_DECL_EXPORT
quint32 ritual_ZNK11QQmlJSScope10lineNumberEv(const QQmlJSScope *self) {
  return self->lineNumber();
}

//  void QQmlJSScope::setLineNumber(quint32 lineNumber)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQmlJSScope13setLineNumberEj(
    QQmlJSScope *self,
    quint32 lineNumber) {
  self->setLineNumber(lineNumber);
}

//  QString QQmlJSScope::resolvedFilePath() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK11QQmlJSScope16resolvedFilePathEv(
    const QQmlJSScope *self) {
  return new QString(self->resolvedFilePath());
}

//  void QQmlJSScope::setResolvedFilePath(const QString &file)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQmlJSScope19setResolvedFilePathERK7QString(
    QQmlJSScope *self,
    const QString *file) {
  self->setResolvedFilePath(*file);
}

//  quint32 QQmlJSScope::lineNumberInResolvedFile() const
extern "C" Q_DECL_EXPORT
quint32 ritual_ZNK11QQmlJSScope24lineNumberInResolvedFileEv(
    const QQmlJSScope *self) {
  return self->lineNumberInResolvedFile();
}

//  void QQmlJSScope::setLineNumberInResolvedFile(quint32 lineNumber)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQmlJSScope27setLineNumberInResolvedFileEj(
    QQmlJSScope *self,
    quint32 lineNumber) {
  self->setLineNumberInResolvedFile(lineNumber);
}

//  QString QQmlJSScope::internalName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK11QQmlJSScope12internalNameEv(const QQmlJSScope *self) {
  return new QString(self->internalName());
}

//  void QQmlJSScope::setInternalName(const QString &internalName)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQmlJSScope15setInternalNameERK7QString(
    QQmlJSScope *self,
    const QString *internalName) {
  self->setInternalName(*internalName);
}

//  QString QQmlJSScope::augmentedInternalName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK11QQmlJSScope21augmentedInternalNameEv(
    const QQmlJSScope *self) {
  return new QString(self->augmentedInternalName());
}

//  QString QQmlJSScope::prettyName(QAnyStringView name)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN11QQmlJSScope10prettyNameE14QAnyStringView(
    const QString *name) {
  return new QString(QQmlJSScope::prettyName(QAnyStringView(*name)));
}

//  IsComponentRoot QQmlJSScope::componentRootStatus() const
extern "C" Q_DECL_EXPORT
QQmlJSScope::IsComponentRoot ritual_ZNK11QQmlJSScope19componentRootStatusEv(
    const QQmlJSScope *self) {
  return self->componentRootStatus();
}

//  void QQmlJSScope::setAliases(const QStringList &aliases)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQmlJSScope10setAliasesERK5QListI7QStringE(
    QQmlJSScope *self,
    const QList<QString> *aliases) {
  self->setAliases(*aliases);
}

//  QStringList QQmlJSScope::aliases() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK11QQmlJSScope7aliasesEv(const QQmlJSScope *self) {
  return new QList<QString>(self->aliases());
}

//  void QQmlJSScope::setInterfaceNames(const QStringList &interfaces)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQmlJSScope17setInterfaceNamesERK5QListI7QStringE(
    QQmlJSScope *self,
    const QList<QString> *interfaces) {
  self->setInterfaceNames(*interfaces);
}

//  QStringList QQmlJSScope::interfaceNames() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK11QQmlJSScope14interfaceNamesEv(
    const QQmlJSScope *self) {
  return new QList<QString>(self->interfaceNames());
}

//  bool QQmlJSScope::hasInterface(const QString &name) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QQmlJSScope12hasInterfaceERK7QString(
    const QQmlJSScope *self,
    const QString *name) {
  return self->hasInterface(*name);
}

//  bool QQmlJSScope::hasOwnInterface(const QString &name) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QQmlJSScope15hasOwnInterfaceERK7QString(
    const QQmlJSScope *self,
    const QString *name) {
  return self->hasOwnInterface(*name);
}

//  void QQmlJSScope::setOwnDeferredNames(const QStringList &names)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQmlJSScope19setOwnDeferredNamesERK5QListI7QStringE(
    QQmlJSScope *self,
    const QList<QString> *names) {
  self->setOwnDeferredNames(*names);
}

//  QStringList QQmlJSScope::ownDeferredNames() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK11QQmlJSScope16ownDeferredNamesEv(
    const QQmlJSScope *self) {
  return new QList<QString>(self->ownDeferredNames());
}

//  void QQmlJSScope::setOwnImmediateNames(const QStringList &names)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQmlJSScope20setOwnImmediateNamesERK5QListI7QStringE(
    QQmlJSScope *self,
    const QList<QString> *names) {
  self->setOwnImmediateNames(*names);
}

//  QStringList QQmlJSScope::ownImmediateNames() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK11QQmlJSScope17ownImmediateNamesEv(
    const QQmlJSScope *self) {
  return new QList<QString>(self->ownImmediateNames());
}

//  bool QQmlJSScope::isNameDeferred(const QString &name) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QQmlJSScope14isNameDeferredERK7QString(
    const QQmlJSScope *self,
    const QString *name) {
  return self->isNameDeferred(*name);
}

//  void QQmlJSScope::setBaseTypeName(const QString &baseTypeName)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQmlJSScope15setBaseTypeNameERK7QString(
    QQmlJSScope *self,
    const QString *baseTypeName) {
  self->setBaseTypeName(*baseTypeName);
}

//  QString QQmlJSScope::baseTypeName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK11QQmlJSScope12baseTypeNameEv(const QQmlJSScope *self) {
  return new QString(self->baseTypeName());
}

//  QTypeRevision QQmlJSScope::baseTypeRevision() const
extern "C" Q_DECL_EXPORT
QTypeRevision *ritual_ZNK11QQmlJSScope16baseTypeRevisionEv(
    const QQmlJSScope *self) {
  return new QTypeRevision(self->baseTypeRevision());
}

//  QString QQmlJSScope::moduleName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK11QQmlJSScope10moduleNameEv(const QQmlJSScope *self) {
  return new QString(self->moduleName());
}

//  QString QQmlJSScope::ownModuleName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK11QQmlJSScope13ownModuleNameEv(const QQmlJSScope *self) {
  return new QString(self->ownModuleName());
}

//  void QQmlJSScope::setOwnModuleName(const QString &moduleName)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQmlJSScope16setOwnModuleNameERK7QString(
    QQmlJSScope *self,
    const QString *moduleName) {
  self->setOwnModuleName(*moduleName);
}

//  void QQmlJSScope::clearBaseType()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQmlJSScope13clearBaseTypeEv(QQmlJSScope *self) {
  self->clearBaseType();
}

//  void QQmlJSScope::setBaseTypeError(const QString &baseTypeError)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQmlJSScope16setBaseTypeErrorERK7QString(
    QQmlJSScope *self,
    const QString *baseTypeError) {
  self->setBaseTypeError(*baseTypeError);
}

//  QString QQmlJSScope::baseTypeError() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK11QQmlJSScope13baseTypeErrorEv(const QQmlJSScope *self) {
  return new QString(self->baseTypeError());
}

//  void QQmlJSScope::addOwnProperty(const QQmlJSMetaProperty &prop)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQmlJSScope14addOwnPropertyERK18QQmlJSMetaProperty(
    QQmlJSScope *self,
    const QQmlJSMetaProperty *prop) {
  self->addOwnProperty(*prop);
}

//  QHash<QString, QQmlJSMetaProperty> QQmlJSScope::ownProperties() const
extern "C" Q_DECL_EXPORT
QHash<QString, QQmlJSMetaProperty> *ritual_ZNK11QQmlJSScope13ownPropertiesEv(
    const QQmlJSScope *self) {
  return new QHash<QString, QQmlJSMetaProperty>(self->ownProperties());
}

//  QQmlJSMetaProperty QQmlJSScope::ownProperty(const QString &name) const
extern "C" Q_DECL_EXPORT
QQmlJSMetaProperty *ritual_ZNK11QQmlJSScope11ownPropertyERK7QString(
    const QQmlJSScope *self,
    const QString *name) {
  return new QQmlJSMetaProperty(self->ownProperty(*name));
}

//  bool QQmlJSScope::hasOwnProperty(const QString &name) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QQmlJSScope14hasOwnPropertyERK7QString(
    const QQmlJSScope *self,
    const QString *name) {
  return self->hasOwnProperty(*name);
}

//  bool QQmlJSScope::hasProperty(const QString &name) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QQmlJSScope11hasPropertyERK7QString(
    const QQmlJSScope *self,
    const QString *name) {
  return self->hasProperty(*name);
}

//  QQmlJSMetaProperty QQmlJSScope::property(const QString &name) const
extern "C" Q_DECL_EXPORT
QQmlJSMetaProperty *ritual_ZNK11QQmlJSScope8propertyERK7QString(
    const QQmlJSScope *self,
    const QString *name) {
  return new QQmlJSMetaProperty(self->property(*name));
}

//  QHash<QString, QQmlJSMetaProperty> QQmlJSScope::properties() const
extern "C" Q_DECL_EXPORT
QHash<QString, QQmlJSMetaProperty> *ritual_ZNK11QQmlJSScope10propertiesEv(
    const QQmlJSScope *self) {
  return new QHash<QString, QQmlJSMetaProperty>(self->properties());
}

//  void QQmlJSScope::setPropertyLocallyRequired(const QString &name, bool
//      isRequired)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQmlJSScope26setPropertyLocallyRequiredERK7QStringb(
    QQmlJSScope *self,
    const QString *name,
    bool isRequired) {
  self->setPropertyLocallyRequired(*name, isRequired);
}

//  bool QQmlJSScope::isPropertyRequired(const QString &name) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QQmlJSScope18isPropertyRequiredERK7QString(
    const QQmlJSScope *self,
    const QString *name) {
  return self->isPropertyRequired(*name);
}

//  bool QQmlJSScope::isPropertyLocallyRequired(const QString &name) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QQmlJSScope25isPropertyLocallyRequiredERK7QString(
    const QQmlJSScope *self,
    const QString *name) {
  return self->isPropertyLocallyRequired(*name);
}

//  void QQmlJSScope::addOwnPropertyBinding(const QQmlJSMetaPropertyBinding
//      &binding, BindingTargetSpecifier specifier)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQmlJSScope21addOwnPropertyBindingERK25QQmlJSMetaPropertyBindingNS_22BindingTargetSpecifierE(
    QQmlJSScope *self,
    const QQmlJSMetaPropertyBinding *binding,
    QQmlJSScope::BindingTargetSpecifier specifier) {
  self->addOwnPropertyBinding(*binding, specifier);
}

//  QList<QQmlJSMetaPropertyBinding>
//      QQmlJSScope::ownPropertyBindingsInQmlIROrder() const
extern "C" Q_DECL_EXPORT
QList<QQmlJSMetaPropertyBinding> *ritual_ZNK11QQmlJSScope31ownPropertyBindingsInQmlIROrderEv(
    const QQmlJSScope *self) {
  return new QList<QQmlJSMetaPropertyBinding>(
      self->ownPropertyBindingsInQmlIROrder());
}

//  bool QQmlJSScope::hasOwnPropertyBindings(const QString &name) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QQmlJSScope22hasOwnPropertyBindingsERK7QString(
    const QQmlJSScope *self,
    const QString *name) {
  return self->hasOwnPropertyBindings(*name);
}

//  bool QQmlJSScope::hasPropertyBindings(const QString &name) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QQmlJSScope19hasPropertyBindingsERK7QString(
    const QQmlJSScope *self,
    const QString *name) {
  return self->hasPropertyBindings(*name);
}

//  QList<QQmlJSMetaPropertyBinding> QQmlJSScope::propertyBindings(const
//      QString &name) const
extern "C" Q_DECL_EXPORT
QList<QQmlJSMetaPropertyBinding> *ritual_ZNK11QQmlJSScope16propertyBindingsERK7QString(
    const QQmlJSScope *self,
    const QString *name) {
  return new QList<QQmlJSMetaPropertyBinding>(self->propertyBindings(*name));
}

//  bool QQmlJSScope::isResolved() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QQmlJSScope10isResolvedEv(const QQmlJSScope *self) {
  return self->isResolved();
}

//  bool QQmlJSScope::isFullyResolved() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QQmlJSScope15isFullyResolvedEv(const QQmlJSScope *self) {
  return self->isFullyResolved();
}

//  QString QQmlJSScope::ownDefaultPropertyName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK11QQmlJSScope22ownDefaultPropertyNameEv(
    const QQmlJSScope *self) {
  return new QString(self->ownDefaultPropertyName());
}

//  void QQmlJSScope::setOwnDefaultPropertyName(const QString &name)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQmlJSScope25setOwnDefaultPropertyNameERK7QString(
    QQmlJSScope *self,
    const QString *name) {
  self->setOwnDefaultPropertyName(*name);
}

//  QString QQmlJSScope::defaultPropertyName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK11QQmlJSScope19defaultPropertyNameEv(
    const QQmlJSScope *self) {
  return new QString(self->defaultPropertyName());
}

//  QString QQmlJSScope::ownParentPropertyName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK11QQmlJSScope21ownParentPropertyNameEv(
    const QQmlJSScope *self) {
  return new QString(self->ownParentPropertyName());
}

//  void QQmlJSScope::setOwnParentPropertyName(const QString &name)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQmlJSScope24setOwnParentPropertyNameERK7QString(
    QQmlJSScope *self,
    const QString *name) {
  self->setOwnParentPropertyName(*name);
}

//  QString QQmlJSScope::parentPropertyName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK11QQmlJSScope18parentPropertyNameEv(
    const QQmlJSScope *self) {
  return new QString(self->parentPropertyName());
}

//  QString QQmlJSScope::ownAttachedTypeName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK11QQmlJSScope19ownAttachedTypeNameEv(
    const QQmlJSScope *self) {
  return new QString(self->ownAttachedTypeName());
}

//  void QQmlJSScope::setOwnAttachedTypeName(const QString &name)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQmlJSScope22setOwnAttachedTypeNameERK7QString(
    QQmlJSScope *self,
    const QString *name) {
  self->setOwnAttachedTypeName(*name);
}

//  QString QQmlJSScope::attachedTypeName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK11QQmlJSScope16attachedTypeNameEv(
    const QQmlJSScope *self) {
  return new QString(self->attachedTypeName());
}

//  QString QQmlJSScope::extensionTypeName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK11QQmlJSScope17extensionTypeNameEv(
    const QQmlJSScope *self) {
  return new QString(self->extensionTypeName());
}

//  void QQmlJSScope::setExtensionTypeName(const QString &name)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQmlJSScope20setExtensionTypeNameERK7QString(
    QQmlJSScope *self,
    const QString *name) {
  self->setExtensionTypeName(*name);
}

//  AnnotatedScope QQmlJSScope::extensionType() const
extern "C" Q_DECL_EXPORT
QQmlJSScope::AnnotatedScope *ritual_ZNK11QQmlJSScope13extensionTypeEv(
    const QQmlJSScope *self) {
  return new QQmlJSScope::AnnotatedScope(self->extensionType());
}

//  QString QQmlJSScope::elementTypeName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK11QQmlJSScope15elementTypeNameEv(
    const QQmlJSScope *self) {
  return new QString(self->elementTypeName());
}

//  void QQmlJSScope::setElementTypeName(const QString &name)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQmlJSScope18setElementTypeNameERK7QString(
    QQmlJSScope *self,
    const QString *name) {
  self->setElementTypeName(*name);
}

//  void QQmlJSScope::addOwnRuntimeFunctionIndex(QQmlJSMetaMethod::AbsoluteFu
//      nctionIndex index)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQmlJSScope26addOwnRuntimeFunctionIndexEN16QQmlJSMetaMethod21AbsoluteFunctionIndexE(
    QQmlJSScope *self,
    QQmlJSMetaMethod::AbsoluteFunctionIndex index) {
  self->addOwnRuntimeFunctionIndex(index);
}

//  QQmlJSMetaMethod::AbsoluteFunctionIndex QQmlJSScope::ownRuntimeFunctionIn
//      dex(QQmlJSMetaMethod::RelativeFunctionIndex index) const
extern "C" Q_DECL_EXPORT
QQmlJSMetaMethod::AbsoluteFunctionIndex ritual_ZNK11QQmlJSScope23ownRuntimeFunctionIndexEN16QQmlJSMetaMethod21RelativeFunctionIndexE(
    const QQmlJSScope *self,
    QQmlJSMetaMethod::RelativeFunctionIndex index) {
  return self->ownRuntimeFunctionIndex(index);
}

//  bool QQmlJSScope::isComposite() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QQmlJSScope11isCompositeEv(const QQmlJSScope *self) {
  return self->isComposite();
}

//  void QQmlJSScope::setIsComposite(bool v)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQmlJSScope14setIsCompositeEb(QQmlJSScope *self, bool v) {
  self->setIsComposite(v);
}

//  bool QQmlJSScope::isJavaScriptBuiltin() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QQmlJSScope19isJavaScriptBuiltinEv(
    const QQmlJSScope *self) {
  return self->isJavaScriptBuiltin();
}

//  void QQmlJSScope::setIsJavaScriptBuiltin(bool v)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQmlJSScope22setIsJavaScriptBuiltinEb(
    QQmlJSScope *self,
    bool v) {
  self->setIsJavaScriptBuiltin(v);
}

//  bool QQmlJSScope::isOpaqueType() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QQmlJSScope12isOpaqueTypeEv(const QQmlJSScope *self) {
  return self->isOpaqueType();
}

//  void QQmlJSScope::setIsTypeOpaque(bool v)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQmlJSScope15setIsTypeOpaqueEb(QQmlJSScope *self, bool v) {
  self->setIsTypeOpaque(v);
}

//  bool QQmlJSScope::isScript() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QQmlJSScope8isScriptEv(const QQmlJSScope *self) {
  return self->isScript();
}

//  void QQmlJSScope::setIsScript(bool v)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQmlJSScope11setIsScriptEb(QQmlJSScope *self, bool v) {
  self->setIsScript(v);
}

//  bool QQmlJSScope::hasCustomParser() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QQmlJSScope15hasCustomParserEv(const QQmlJSScope *self) {
  return self->hasCustomParser();
}

//  void QQmlJSScope::setHasCustomParser(bool v)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQmlJSScope18setHasCustomParserEb(
    QQmlJSScope *self,
    bool v) {
  self->setHasCustomParser(v);
}

//  bool QQmlJSScope::isArrayScope() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QQmlJSScope12isArrayScopeEv(const QQmlJSScope *self) {
  return self->isArrayScope();
}

//  void QQmlJSScope::setIsArrayScope(bool v)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQmlJSScope15setIsArrayScopeEb(QQmlJSScope *self, bool v) {
  self->setIsArrayScope(v);
}

//  bool QQmlJSScope::isInlineComponent() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QQmlJSScope17isInlineComponentEv(const QQmlJSScope *self) {
  return self->isInlineComponent();
}

//  void QQmlJSScope::setIsInlineComponent(bool v)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQmlJSScope20setIsInlineComponentEb(
    QQmlJSScope *self,
    bool v) {
  self->setIsInlineComponent(v);
}

//  bool QQmlJSScope::isWrappedInImplicitComponent() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QQmlJSScope28isWrappedInImplicitComponentEv(
    const QQmlJSScope *self) {
  return self->isWrappedInImplicitComponent();
}

//  void QQmlJSScope::setIsWrappedInImplicitComponent(bool v)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQmlJSScope31setIsWrappedInImplicitComponentEb(
    QQmlJSScope *self,
    bool v) {
  self->setIsWrappedInImplicitComponent(v);
}

//  bool QQmlJSScope::isAssignedToUnknownProperty() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QQmlJSScope27isAssignedToUnknownPropertyEv(
    const QQmlJSScope *self) {
  return self->isAssignedToUnknownProperty();
}

//  void QQmlJSScope::setAssignedToUnknownProperty(bool v)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQmlJSScope28setAssignedToUnknownPropertyEb(
    QQmlJSScope *self,
    bool v) {
  self->setAssignedToUnknownProperty(v);
}

//  bool QQmlJSScope::extensionIsJavaScript() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QQmlJSScope21extensionIsJavaScriptEv(
    const QQmlJSScope *self) {
  return self->extensionIsJavaScript();
}

//  void QQmlJSScope::setExtensionIsJavaScript(bool v)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQmlJSScope24setExtensionIsJavaScriptEb(
    QQmlJSScope *self,
    bool v) {
  self->setExtensionIsJavaScript(v);
}

//  bool QQmlJSScope::extensionIsNamespace() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QQmlJSScope20extensionIsNamespaceEv(
    const QQmlJSScope *self) {
  return self->extensionIsNamespace();
}

//  void QQmlJSScope::setExtensionIsNamespace(bool v)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQmlJSScope23setExtensionIsNamespaceEb(
    QQmlJSScope *self,
    bool v) {
  self->setExtensionIsNamespace(v);
}

//  bool QQmlJSScope::isListProperty() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QQmlJSScope14isListPropertyEv(const QQmlJSScope *self) {
  return self->isListProperty();
}

//  void QQmlJSScope::setIsListProperty(bool v)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQmlJSScope17setIsListPropertyEb(QQmlJSScope *self, bool v) {
  self->setIsListProperty(v);
}

//  bool QQmlJSScope::isSingleton() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QQmlJSScope11isSingletonEv(const QQmlJSScope *self) {
  return self->isSingleton();
}

//  void QQmlJSScope::setIsSingleton(bool v)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQmlJSScope14setIsSingletonEb(QQmlJSScope *self, bool v) {
  self->setIsSingleton(v);
}

//  bool QQmlJSScope::enforcesScopedEnums() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QQmlJSScope19enforcesScopedEnumsEv(
    const QQmlJSScope *self) {
  return self->enforcesScopedEnums();
}

//  void QQmlJSScope::setEnforcesScopedEnumsFlag(bool v)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQmlJSScope26setEnforcesScopedEnumsFlagEb(
    QQmlJSScope *self,
    bool v) {
  self->setEnforcesScopedEnumsFlag(v);
}

//  bool QQmlJSScope::isCreatable() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QQmlJSScope11isCreatableEv(const QQmlJSScope *self) {
  return self->isCreatable();
}

//  void QQmlJSScope::setCreatableFlag(bool v)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQmlJSScope16setCreatableFlagEb(QQmlJSScope *self, bool v) {
  self->setCreatableFlag(v);
}

//  bool QQmlJSScope::isStructured() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QQmlJSScope12isStructuredEv(const QQmlJSScope *self) {
  return self->isStructured();
}

//  void QQmlJSScope::setStructuredFlag(bool v)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQmlJSScope17setStructuredFlagEb(QQmlJSScope *self, bool v) {
  self->setStructuredFlag(v);
}

//  bool QQmlJSScope::isFileRootComponent() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QQmlJSScope19isFileRootComponentEv(
    const QQmlJSScope *self) {
  return self->isFileRootComponent();
}

//  void QQmlJSScope::setIsRootFileComponentFlag(bool v)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQmlJSScope26setIsRootFileComponentFlagEb(
    QQmlJSScope *self,
    bool v) {
  self->setIsRootFileComponentFlag(v);
}

//  bool QQmlJSScope::isSelfExtension() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QQmlJSScope15isSelfExtensionEv(const QQmlJSScope *self) {
  return self->isSelfExtension();
}

//  void QQmlJSScope::setIsSelfExtension(bool v)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQmlJSScope18setIsSelfExtensionEb(
    QQmlJSScope *self,
    bool v) {
  self->setIsSelfExtension(v);
}

//  void QQmlJSScope::setAccessSemantics(AccessSemantics semantics)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQmlJSScope18setAccessSemanticsEN6QQmlSA15AccessSemanticsE(
    QQmlJSScope *self,
    QQmlJSScope::AccessSemantics semantics) {
  self->setAccessSemantics(semantics);
}

//  AccessSemantics QQmlJSScope::accessSemantics() const
extern "C" Q_DECL_EXPORT
QQmlJSScope::AccessSemantics ritual_ZNK11QQmlJSScope15accessSemanticsEv(
    const QQmlJSScope *self) {
  return self->accessSemantics();
}

//  bool QQmlJSScope::isReferenceType() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QQmlJSScope15isReferenceTypeEv(const QQmlJSScope *self) {
  return self->isReferenceType();
}

//  bool QQmlJSScope::isValueType() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QQmlJSScope11isValueTypeEv(const QQmlJSScope *self) {
  return self->isValueType();
}

//  void QQmlJSScope::setInlineComponentName(const QString
//      &inlineComponentName)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQmlJSScope22setInlineComponentNameERK7QString(
    QQmlJSScope *self,
    const QString *inlineComponentName) {
  self->setInlineComponentName(*inlineComponentName);
}

//  void QQmlJSScope::setSourceLocation(const QQmlJS::SourceLocation
//      &sourceLocation)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQmlJSScope17setSourceLocationERKN6QQmlJS14SourceLocationE(
    QQmlJSScope *self,
    const QQmlJS::SourceLocation *sourceLocation) {
  self->setSourceLocation(*sourceLocation);
}

//  QQmlJS::SourceLocation QQmlJSScope::sourceLocation() const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_ZNK11QQmlJSScope14sourceLocationEv(
    const QQmlJSScope *self) {
  return new QQmlJS::SourceLocation(self->sourceLocation());
}

//  void QQmlJSScope::setIdSourceLocation(const QQmlJS::SourceLocation
//      &sourceLocation)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQmlJSScope19setIdSourceLocationERKN6QQmlJS14SourceLocationE(
    QQmlJSScope *self,
    const QQmlJS::SourceLocation *sourceLocation) {
  self->setIdSourceLocation(*sourceLocation);
}

//  QQmlJS::SourceLocation QQmlJSScope::idSourceLocation() const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_ZNK11QQmlJSScope16idSourceLocationEv(
    const QQmlJSScope *self) {
  return new QQmlJS::SourceLocation(self->idSourceLocation());
}

//  bool QQmlJSScope::isInCustomParserParent() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QQmlJSScope22isInCustomParserParentEv(
    const QQmlJSScope *self) {
  return self->isInCustomParserParent();
}

//  qsizetype QQmlJSScope::sizeofQQmlSAElement()
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZN11QQmlJSScope19sizeofQQmlSAElementEv() {
  return QQmlJSScope::sizeofQQmlSAElement();
}

//  QQmlJSScope::QQmlJSScope(const QString &internalName)
extern "C" Q_DECL_EXPORT
QQmlJSScope *ritual_ZN11QQmlJSScopeC1ERK7QString(
    const QString *internalName) {
  return new QQmlJSScope(*internalName);
}

//  QQmlJSScope::QQmlJSScope()
extern "C" Q_DECL_EXPORT
QQmlJSScope *ritual_ZN11QQmlJSScopeC1Ev() {
  return new QQmlJSScope();
}

//  void QQmlJSScope::addOwnPropertyBindingInQmlIROrder(const
//      QQmlJSMetaPropertyBinding &binding, BindingTargetSpecifier specifier)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQmlJSScope33addOwnPropertyBindingInQmlIROrderERK25QQmlJSMetaPropertyBindingNS_22BindingTargetSpecifierE(
    QQmlJSScope *self,
    const QQmlJSMetaPropertyBinding *binding,
    QQmlJSScope::BindingTargetSpecifier specifier) {
  self->addOwnPropertyBindingInQmlIROrder(*binding, specifier);
}

//  bool QQmlJSScope::hasEnforcesScopedEnumsFlag() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QQmlJSScope26hasEnforcesScopedEnumsFlagEv(
    const QQmlJSScope *self) {
  return self->hasEnforcesScopedEnumsFlag();
}

//  bool QQmlJSScope::hasCreatableFlag() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QQmlJSScope16hasCreatableFlagEv(const QQmlJSScope *self) {
  return self->hasCreatableFlag();
}

//  bool QQmlJSScope::hasStructuredFlag() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QQmlJSScope17hasStructuredFlagEv(const QQmlJSScope *self) {
  return self->hasStructuredFlag();
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlJSScope::QQmlJSScope(QQmlJSScope &&a0)
extern "C" Q_DECL_EXPORT
QQmlJSScope *ritual_ZN11QQmlJSScopeC1EOS_(QQmlJSScope *a0) {
  return new QQmlJSScope(std::move(*a0));
}

//  QQmlJSScope &QQmlJSScope::operator=(QQmlJSScope &&a0)
extern "C" Q_DECL_EXPORT
QQmlJSScope *ritual_ZN11QQmlJSScopeaSEOS_(
    QQmlJSScope *self,
    QQmlJSScope *a0) {
  return &(self->operator=(std::move(*a0)));
}

//  QQmlJSScope::QQmlJSScope(const QQmlJSScope &a0)
extern "C" Q_DECL_EXPORT
QQmlJSScope *ritual_ZN11QQmlJSScopeC1ERKS_(const QQmlJSScope *a0) {
  return new QQmlJSScope(*a0);
}

//  QQmlJSScope &QQmlJSScope::operator=(const QQmlJSScope &a0)
extern "C" Q_DECL_EXPORT
QQmlJSScope *ritual_ZN11QQmlJSScopeaSERKS_(
    QQmlJSScope *self,
    const QQmlJSScope *a0) {
  return &(self->operator=(*a0));
}

//  reads the data member QHash<QString, QQmlJSMetaProperty>
//      QQmlJSScope::m_properties
extern "C" Q_DECL_EXPORT
QHash<QString, QQmlJSMetaProperty> *ritual_get_11QQmlJSScope12m_properties(
    QQmlJSScope *self) {
  return &self->m_properties;
}

//  writes the data member QHash<QString, QQmlJSMetaProperty>
//      QQmlJSScope::m_properties
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlJSScope12m_properties(
    QQmlJSScope *self,
    const QHash<QString, QQmlJSMetaProperty> *value) {
  self->m_properties = *value;
}

//  reads the data member QList<QQmlJSMetaMethod::AbsoluteFunctionIndex>
//      QQmlJSScope::m_runtimeFunctionIndices
extern "C" Q_DECL_EXPORT
QList<QQmlJSMetaMethod::AbsoluteFunctionIndex> *ritual_get_11QQmlJSScope24m_runtimeFunctionIndices(
    QQmlJSScope *self) {
  return &self->m_runtimeFunctionIndices;
}

//  writes the data member QList<QQmlJSMetaMethod::AbsoluteFunctionIndex>
//      QQmlJSScope::m_runtimeFunctionIndices
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlJSScope24m_runtimeFunctionIndices(
    QQmlJSScope *self,
    const QList<QQmlJSMetaMethod::AbsoluteFunctionIndex> *value) {
  self->m_runtimeFunctionIndices = *value;
}

//  reads the data member QHash<QString, QQmlJSMetaEnum>
//      QQmlJSScope::m_enumerations
extern "C" Q_DECL_EXPORT
QHash<QString, QQmlJSMetaEnum> *ritual_get_11QQmlJSScope14m_enumerations(
    QQmlJSScope *self) {
  return &self->m_enumerations;
}

//  writes the data member QHash<QString, QQmlJSMetaEnum>
//      QQmlJSScope::m_enumerations
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlJSScope14m_enumerations(
    QQmlJSScope *self,
    const QHash<QString, QQmlJSMetaEnum> *value) {
  self->m_enumerations = *value;
}

//  reads the data member QList<QQmlJSAnnotation> QQmlJSScope::m_annotations
extern "C" Q_DECL_EXPORT
QList<QQmlJSAnnotation> *ritual_get_11QQmlJSScope13m_annotations(
    QQmlJSScope *self) {
  return &self->m_annotations;
}

//  writes the data member QList<QQmlJSAnnotation> QQmlJSScope::m_annotations
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlJSScope13m_annotations(
    QQmlJSScope *self,
    const QList<QQmlJSAnnotation> *value) {
  self->m_annotations = *value;
}

//  reads the data member QString QQmlJSScope::m_filePath
extern "C" Q_DECL_EXPORT
QString *ritual_get_11QQmlJSScope10m_filePath(QQmlJSScope *self) {
  return new QString(self->m_filePath);
}

//  writes the data member QString QQmlJSScope::m_filePath
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlJSScope10m_filePath(
    QQmlJSScope *self,
    const QString *value) {
  self->m_filePath = *value;
}

//  reads the data member QString QQmlJSScope::m_resolvedFilePath
extern "C" Q_DECL_EXPORT
QString *ritual_get_11QQmlJSScope18m_resolvedFilePath(QQmlJSScope *self) {
  return new QString(self->m_resolvedFilePath);
}

//  writes the data member QString QQmlJSScope::m_resolvedFilePath
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlJSScope18m_resolvedFilePath(
    QQmlJSScope *self,
    const QString *value) {
  self->m_resolvedFilePath = *value;
}

//  reads the data member QString QQmlJSScope::m_internalName
extern "C" Q_DECL_EXPORT
QString *ritual_get_11QQmlJSScope14m_internalName(QQmlJSScope *self) {
  return new QString(self->m_internalName);
}

//  writes the data member QString QQmlJSScope::m_internalName
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlJSScope14m_internalName(
    QQmlJSScope *self,
    const QString *value) {
  self->m_internalName = *value;
}

//  reads the data member QString QQmlJSScope::m_baseTypeNameOrError
extern "C" Q_DECL_EXPORT
QString *ritual_get_11QQmlJSScope21m_baseTypeNameOrError(QQmlJSScope *self) {
  return new QString(self->m_baseTypeNameOrError);
}

//  writes the data member QString QQmlJSScope::m_baseTypeNameOrError
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlJSScope21m_baseTypeNameOrError(
    QQmlJSScope *self,
    const QString *value) {
  self->m_baseTypeNameOrError = *value;
}

//  reads the data member ScopeType QQmlJSScope::m_scopeType
extern "C" Q_DECL_EXPORT
QQmlJSScope::ScopeType ritual_get_11QQmlJSScope11m_scopeType(
    QQmlJSScope *self) {
  return self->m_scopeType;
}

//  writes the data member ScopeType QQmlJSScope::m_scopeType
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlJSScope11m_scopeType(
    QQmlJSScope *self,
    QQmlJSScope::ScopeType value) {
  self->m_scopeType = value;
}

//  reads the data member QStringList QQmlJSScope::m_aliases
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_11QQmlJSScope9m_aliases(QQmlJSScope *self) {
  return &self->m_aliases;
}

//  writes the data member QStringList QQmlJSScope::m_aliases
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlJSScope9m_aliases(
    QQmlJSScope *self,
    const QList<QString> *value) {
  self->m_aliases = *value;
}

//  reads the data member QStringList QQmlJSScope::m_interfaceNames
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_11QQmlJSScope16m_interfaceNames(
    QQmlJSScope *self) {
  return &self->m_interfaceNames;
}

//  writes the data member QStringList QQmlJSScope::m_interfaceNames
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlJSScope16m_interfaceNames(
    QQmlJSScope *self,
    const QList<QString> *value) {
  self->m_interfaceNames = *value;
}

//  reads the data member QStringList QQmlJSScope::m_ownDeferredNames
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_11QQmlJSScope18m_ownDeferredNames(
    QQmlJSScope *self) {
  return &self->m_ownDeferredNames;
}

//  writes the data member QStringList QQmlJSScope::m_ownDeferredNames
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlJSScope18m_ownDeferredNames(
    QQmlJSScope *self,
    const QList<QString> *value) {
  self->m_ownDeferredNames = *value;
}

//  reads the data member QStringList QQmlJSScope::m_ownImmediateNames
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_11QQmlJSScope19m_ownImmediateNames(
    QQmlJSScope *self) {
  return &self->m_ownImmediateNames;
}

//  writes the data member QStringList QQmlJSScope::m_ownImmediateNames
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlJSScope19m_ownImmediateNames(
    QQmlJSScope *self,
    const QList<QString> *value) {
  self->m_ownImmediateNames = *value;
}

//  reads the data member QString QQmlJSScope::m_defaultPropertyName
extern "C" Q_DECL_EXPORT
QString *ritual_get_11QQmlJSScope21m_defaultPropertyName(QQmlJSScope *self) {
  return new QString(self->m_defaultPropertyName);
}

//  writes the data member QString QQmlJSScope::m_defaultPropertyName
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlJSScope21m_defaultPropertyName(
    QQmlJSScope *self,
    const QString *value) {
  self->m_defaultPropertyName = *value;
}

//  reads the data member QString QQmlJSScope::m_parentPropertyName
extern "C" Q_DECL_EXPORT
QString *ritual_get_11QQmlJSScope20m_parentPropertyName(QQmlJSScope *self) {
  return new QString(self->m_parentPropertyName);
}

//  writes the data member QString QQmlJSScope::m_parentPropertyName
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlJSScope20m_parentPropertyName(
    QQmlJSScope *self,
    const QString *value) {
  self->m_parentPropertyName = *value;
}

//  reads the data member QString QQmlJSScope::m_attachedTypeName
extern "C" Q_DECL_EXPORT
QString *ritual_get_11QQmlJSScope18m_attachedTypeName(QQmlJSScope *self) {
  return new QString(self->m_attachedTypeName);
}

//  writes the data member QString QQmlJSScope::m_attachedTypeName
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlJSScope18m_attachedTypeName(
    QQmlJSScope *self,
    const QString *value) {
  self->m_attachedTypeName = *value;
}

//  reads the data member QStringList QQmlJSScope::m_requiredPropertyNames
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_11QQmlJSScope23m_requiredPropertyNames(
    QQmlJSScope *self) {
  return &self->m_requiredPropertyNames;
}

//  writes the data member QStringList QQmlJSScope::m_requiredPropertyNames
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlJSScope23m_requiredPropertyNames(
    QQmlJSScope *self,
    const QList<QString> *value) {
  self->m_requiredPropertyNames = *value;
}

//  reads the data member QString QQmlJSScope::m_elementTypeName
extern "C" Q_DECL_EXPORT
QString *ritual_get_11QQmlJSScope17m_elementTypeName(QQmlJSScope *self) {
  return new QString(self->m_elementTypeName);
}

//  writes the data member QString QQmlJSScope::m_elementTypeName
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlJSScope17m_elementTypeName(
    QQmlJSScope *self,
    const QString *value) {
  self->m_elementTypeName = *value;
}

//  reads the data member QString QQmlJSScope::m_extensionTypeName
extern "C" Q_DECL_EXPORT
QString *ritual_get_11QQmlJSScope19m_extensionTypeName(QQmlJSScope *self) {
  return new QString(self->m_extensionTypeName);
}

//  writes the data member QString QQmlJSScope::m_extensionTypeName
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlJSScope19m_extensionTypeName(
    QQmlJSScope *self,
    const QString *value) {
  self->m_extensionTypeName = *value;
}

//  reads the data member Flags QQmlJSScope::m_flags
extern "C" Q_DECL_EXPORT
int ritual_get_11QQmlJSScope7m_flags(QQmlJSScope *self) {
  return static_cast<int>(self->m_flags.toInt());
}

//  writes the data member Flags QQmlJSScope::m_flags
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlJSScope7m_flags(QQmlJSScope *self, int value) {
  self->m_flags = QFlags<QQmlJSScope::Flag>::fromInt(value);
}

//  reads the data member AccessSemantics QQmlJSScope::m_semantics
extern "C" Q_DECL_EXPORT
QQmlJSScope::AccessSemantics ritual_get_11QQmlJSScope11m_semantics(
    QQmlJSScope *self) {
  return self->m_semantics;
}

//  writes the data member AccessSemantics QQmlJSScope::m_semantics
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlJSScope11m_semantics(
    QQmlJSScope *self,
    QQmlJSScope::AccessSemantics value) {
  self->m_semantics = value;
}

//  reads the data member QQmlJS::SourceLocation
//      QQmlJSScope::m_sourceLocation
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_get_11QQmlJSScope16m_sourceLocation(
    QQmlJSScope *self) {
  return &self->m_sourceLocation;
}

//  writes the data member QQmlJS::SourceLocation
//      QQmlJSScope::m_sourceLocation
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlJSScope16m_sourceLocation(
    QQmlJSScope *self,
    const QQmlJS::SourceLocation *value) {
  self->m_sourceLocation = *value;
}

//  reads the data member QQmlJS::SourceLocation
//      QQmlJSScope::m_idSourceLocation
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_get_11QQmlJSScope18m_idSourceLocation(
    QQmlJSScope *self) {
  return &self->m_idSourceLocation;
}

//  writes the data member QQmlJS::SourceLocation
//      QQmlJSScope::m_idSourceLocation
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlJSScope18m_idSourceLocation(
    QQmlJSScope *self,
    const QQmlJS::SourceLocation *value) {
  self->m_idSourceLocation = *value;
}

//  reads the data member QString QQmlJSScope::m_moduleName
extern "C" Q_DECL_EXPORT
QString *ritual_get_11QQmlJSScope12m_moduleName(QQmlJSScope *self) {
  return new QString(self->m_moduleName);
}

//  writes the data member QString QQmlJSScope::m_moduleName
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlJSScope12m_moduleName(
    QQmlJSScope *self,
    const QString *value) {
  self->m_moduleName = *value;
}

//  reads the data member quint32 QQmlJSScope::m_lineNumberInResolvedFile
extern "C" Q_DECL_EXPORT
quint32 ritual_get_11QQmlJSScope26m_lineNumberInResolvedFile(
    QQmlJSScope *self) {
  return self->m_lineNumberInResolvedFile;
}

//  writes the data member quint32 QQmlJSScope::m_lineNumberInResolvedFile
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlJSScope26m_lineNumberInResolvedFile(
    QQmlJSScope *self,
    quint32 value) {
  self->m_lineNumberInResolvedFile = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtQmlCompiler/private/qqmljscontextualtypes_p.h>
#include <QtQmlCompiler/qqmlsa.h>

//  QQmlJSScope::Ptr QQmlJSScope::create()
extern "C" Q_DECL_EXPORT
QQmlJSScope::Ptr *ritual_ZN11QQmlJSScope6createEv() {
  return new QQmlJSScope::Ptr(QQmlJSScope::create());
}

//  const QQmlJSScope::Ptr &QQmlJSScope::resetForReparse(const
//      QQmlJSScope::Ptr &scope)
extern "C" Q_DECL_EXPORT
const QQmlJSScope::Ptr *ritual_ZN11QQmlJSScope15resetForReparseERK22QDeferredSharedPointerIS_E(
    const QQmlJSScope::Ptr *scope) {
  return &(QQmlJSScope::resetForReparse(*scope));
}

//  QQmlJSScope::ConstPtr QQmlJSScope::findCurrentQMLScope(const
//      QQmlJSScope::ConstPtr &scope)
extern "C" Q_DECL_EXPORT
QQmlJSScope::ConstPtr *ritual_ZN11QQmlJSScope19findCurrentQMLScopeERK22QDeferredSharedPointerIKS_E(
    const QQmlJSScope::ConstPtr *scope) {
  return new QQmlJSScope::ConstPtr(QQmlJSScope::findCurrentQMLScope(*scope));
}

//  QQmlJSScope::Ptr QQmlJSScope::parentScope()
extern "C" Q_DECL_EXPORT
QQmlJSScope::Ptr *ritual_ZN11QQmlJSScope11parentScopeEv(QQmlJSScope *self) {
  return new QQmlJSScope::Ptr(self->parentScope());
}

//  QQmlJSScope::ConstPtr QQmlJSScope::parentScope() const
extern "C" Q_DECL_EXPORT
QQmlJSScope::ConstPtr *ritual_ZNK11QQmlJSScope11parentScopeEv(
    const QQmlJSScope *self) {
  return new QQmlJSScope::ConstPtr(self->parentScope());
}

//  void QQmlJSScope::reparent(const QQmlJSScope::Ptr &parentScope, const
//      QQmlJSScope::Ptr &childScope)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQmlJSScope8reparentERK22QDeferredSharedPointerIS_ES3_(
    const QQmlJSScope::Ptr *parentScope,
    const QQmlJSScope::Ptr *childScope) {
  QQmlJSScope::reparent(*parentScope, *childScope);
}

//  QHash<QString, JavaScriptIdentifier> QQmlJSScope::ownJSIdentifiers()
//      const
extern "C" Q_DECL_EXPORT
QHash<QString, QQmlJSScope::JavaScriptIdentifier> *ritual_ZNK11QQmlJSScope16ownJSIdentifiersEv(
    const QQmlJSScope *self) {
  return new QHash<QString, QQmlJSScope::JavaScriptIdentifier>(
      self->ownJSIdentifiers());
}

//  QMultiHash<QString, QQmlJSMetaMethod> QQmlJSScope::ownMethods() const
extern "C" Q_DECL_EXPORT
QMultiHash<QString, QQmlJSMetaMethod> *ritual_ZNK11QQmlJSScope10ownMethodsEv(
    const QQmlJSScope *self) {
  return new QMultiHash<QString, QQmlJSMetaMethod>(self->ownMethods());
}

//  QQmlJSScope::ConstPtr QQmlJSScope::baseType() const
extern "C" Q_DECL_EXPORT
QQmlJSScope::ConstPtr *ritual_ZNK11QQmlJSScope8baseTypeEv(
    const QQmlJSScope *self) {
  return new QQmlJSScope::ConstPtr(self->baseType());
}

//  QMultiHash<QString, QQmlJSMetaPropertyBinding>
//      QQmlJSScope::ownPropertyBindings() const
extern "C" Q_DECL_EXPORT
QMultiHash<QString, QQmlJSMetaPropertyBinding> *ritual_ZNK11QQmlJSScope19ownPropertyBindingsEv(
    const QQmlJSScope *self) {
  return new QMultiHash<QString, QQmlJSMetaPropertyBinding>(
      self->ownPropertyBindings());
}

//  std::pair<QMultiHash<QString, QQmlJSMetaPropertyBinding>::const_iterator,
//      QMultiHash<QString, QQmlJSMetaPropertyBinding>::const_iterator>
//      QQmlJSScope::ownPropertyBindings(const QString &name) const
extern "C" Q_DECL_EXPORT
std::pair<QMultiHash<QString, QQmlJSMetaPropertyBinding>::const_iterator, QMultiHash<QString, QQmlJSMetaPropertyBinding>::const_iterator> *ritual_ZNK11QQmlJSScope19ownPropertyBindingsERK7QString(
    const QQmlJSScope *self,
    const QString *name) {
  return new std::pair<QMultiHash<QString, QQmlJSMetaPropertyBinding>::const_iterator, QMultiHash<QString, QQmlJSMetaPropertyBinding>::const_iterator>(
      self->ownPropertyBindings(
          *name));
}

//  AnnotatedScope QQmlJSScope::ownerOfProperty(const QQmlJSScope::ConstPtr
//      &self_, const QString &name)
extern "C" Q_DECL_EXPORT
QQmlJSScope::AnnotatedScope *ritual_ZN11QQmlJSScope15ownerOfPropertyERK22QDeferredSharedPointerIKS_ERK7QString(
    const QQmlJSScope::ConstPtr *self_,
    const QString *name) {
  return new QQmlJSScope::AnnotatedScope(
      QQmlJSScope::ownerOfProperty(
          *self_,
          *name));
}

//  AnnotatedScope QQmlJSScope::ownerOfMethod(const QQmlJSScope::ConstPtr
//      &self_, const QString &name)
extern "C" Q_DECL_EXPORT
QQmlJSScope::AnnotatedScope *ritual_ZN11QQmlJSScope13ownerOfMethodERK22QDeferredSharedPointerIKS_ERK7QString(
    const QQmlJSScope::ConstPtr *self_,
    const QString *name) {
  return new QQmlJSScope::AnnotatedScope(
      QQmlJSScope::ownerOfMethod(
          *self_,
          *name));
}

//  AnnotatedScope QQmlJSScope::ownerOfEnum(const QQmlJSScope::ConstPtr
//      &self_, const QString &name)
extern "C" Q_DECL_EXPORT
QQmlJSScope::AnnotatedScope *ritual_ZN11QQmlJSScope11ownerOfEnumERK22QDeferredSharedPointerIKS_ERK7QString(
    const QQmlJSScope::ConstPtr *self_,
    const QString *name) {
  return new QQmlJSScope::AnnotatedScope(
      QQmlJSScope::ownerOfEnum(
          *self_,
          *name));
}

//  QQmlJSScope::ConstPtr QQmlJSScope::ownAttachedType() const
extern "C" Q_DECL_EXPORT
QQmlJSScope::ConstPtr *ritual_ZNK11QQmlJSScope15ownAttachedTypeEv(
    const QQmlJSScope *self) {
  return new QQmlJSScope::ConstPtr(self->ownAttachedType());
}

//  QQmlJSScope::ConstPtr QQmlJSScope::attachedType() const
extern "C" Q_DECL_EXPORT
QQmlJSScope::ConstPtr *ritual_ZNK11QQmlJSScope12attachedTypeEv(
    const QQmlJSScope *self) {
  return new QQmlJSScope::ConstPtr(self->attachedType());
}

//  QQmlJSScope::ConstPtr QQmlJSScope::elementType() const
extern "C" Q_DECL_EXPORT
QQmlJSScope::ConstPtr *ritual_ZNK11QQmlJSScope11elementTypeEv(
    const QQmlJSScope *self) {
  return new QQmlJSScope::ConstPtr(self->elementType());
}

//  QQmlJSScope::ConstPtr QQmlJSScope::listType() const
extern "C" Q_DECL_EXPORT
QQmlJSScope::ConstPtr *ritual_ZNK11QQmlJSScope8listTypeEv(
    const QQmlJSScope *self) {
  return new QQmlJSScope::ConstPtr(self->listType());
}

//  QQmlJSScope::Ptr QQmlJSScope::listType()
extern "C" Q_DECL_EXPORT
QQmlJSScope::Ptr *ritual_ZN11QQmlJSScope8listTypeEv(QQmlJSScope *self) {
  return new QQmlJSScope::Ptr(self->listType());
}

//  std::optional<JavaScriptIdentifier> QQmlJSScope::jsIdentifier(const
//      QString &id) const
extern "C" Q_DECL_EXPORT
QQmlJSScope::JavaScriptIdentifier *ritual_ZNK11QQmlJSScope12jsIdentifierERK7QString(
    const QQmlJSScope *self,
    const QString *id) {
  return [](std::optional<QQmlJSScope::JavaScriptIdentifier> given) -> QQmlJSScope::JavaScriptIdentifier * {
    return given ? new QQmlJSScope::JavaScriptIdentifier(std::move(*given)) : nullptr;
  }(
      self->jsIdentifier(
          *id));
}

//  std::optional<JavaScriptIdentifier> QQmlJSScope::ownJSIdentifier(const
//      QString &id) const
extern "C" Q_DECL_EXPORT
QQmlJSScope::JavaScriptIdentifier *ritual_ZNK11QQmlJSScope15ownJSIdentifierERK7QString(
    const QQmlJSScope *self,
    const QString *id) {
  return [](std::optional<QQmlJSScope::JavaScriptIdentifier> given) -> QQmlJSScope::JavaScriptIdentifier * {
    return given ? new QQmlJSScope::JavaScriptIdentifier(std::move(*given)) : nullptr;
  }(
      self->ownJSIdentifier(
          *id));
}

//  QQmlJS::ChildScopesIterator QQmlJSScope::childScopesBegin() const
extern "C" Q_DECL_EXPORT
QQmlJS::ChildScopesIterator *ritual_ZNK11QQmlJSScope16childScopesBeginEv(
    const QQmlJSScope *self) {
  return new QQmlJS::ChildScopesIterator(self->childScopesBegin());
}

//  QQmlJS::ChildScopesIterator QQmlJSScope::childScopesEnd() const
extern "C" Q_DECL_EXPORT
QQmlJS::ChildScopesIterator *ritual_ZNK11QQmlJSScope14childScopesEndEv(
    const QQmlJSScope *self) {
  return new QQmlJS::ChildScopesIterator(self->childScopesEnd());
}

//  std::optional<QString> QQmlJSScope::inlineComponentName() const
extern "C" Q_DECL_EXPORT
std::optional<QString> *ritual_ZNK11QQmlJSScope19inlineComponentNameEv(
    const QQmlJSScope *self) {
  return new std::optional<QString>(self->inlineComponentName());
}

//  InlineComponentOrDocumentRootName
//      QQmlJSScope::enclosingInlineComponentName() const
extern "C" Q_DECL_EXPORT
QQmlJSScope::InlineComponentOrDocumentRootName *ritual_ZNK11QQmlJSScope28enclosingInlineComponentNameEv(
    const QQmlJSScope *self) {
  return new QQmlJSScope::InlineComponentOrDocumentRootName(
      self->enclosingInlineComponentName());
}

//  QList<QQmlJSScope::Ptr> QQmlJSScope::childScopes()
extern "C" Q_DECL_EXPORT
QList<QQmlJSScope::Ptr> *ritual_ZN11QQmlJSScope11childScopesEv(
    QQmlJSScope *self) {
  return new QList<QQmlJSScope::Ptr>(self->childScopes());
}

//  QList<QQmlJSScope::ConstPtr> QQmlJSScope::childScopes() const
extern "C" Q_DECL_EXPORT
QList<QQmlJSScope::ConstPtr> *ritual_ZNK11QQmlJSScope11childScopesEv(
    const QQmlJSScope *self) {
  return new QList<QQmlJSScope::ConstPtr>(self->childScopes());
}

//  QTypeRevision QQmlJSScope::resolveTypes(const Ptr &self_, const
//      QQmlJS::ContextualTypes &contextualTypes, QSet<QString> *usedTypes)
extern "C" Q_DECL_EXPORT
QTypeRevision *ritual_ZN11QQmlJSScope12resolveTypesERK22QDeferredSharedPointerIS_ERKN6QQmlJS15ContextualTypesEP4QSetI7QStringE(
    const QQmlJSScope::Ptr *self_,
    const QQmlJS::ContextualTypes *contextualTypes,
    QSet<QString> *usedTypes) {
  return new QTypeRevision(
      QQmlJSScope::resolveTypes(
          *self_,
          *contextualTypes,
          usedTypes));
}

//  void QQmlJSScope::resolveNonEnumTypes(const QQmlJSScope::Ptr &self_,
//      const QQmlJS::ContextualTypes &contextualTypes, QSet<QString>
//      *usedTypes)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQmlJSScope19resolveNonEnumTypesERK22QDeferredSharedPointerIS_ERKN6QQmlJS15ContextualTypesEP4QSetI7QStringE(
    const QQmlJSScope::Ptr *self_,
    const QQmlJS::ContextualTypes *contextualTypes,
    QSet<QString> *usedTypes) {
  QQmlJSScope::resolveNonEnumTypes(*self_, *contextualTypes, usedTypes);
}

//  void QQmlJSScope::resolveEnums(const QQmlJSScope::Ptr &self_, const
//      QQmlJS::ContextualTypes &contextualTypes, QSet<QString> *usedTypes)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQmlJSScope12resolveEnumsERK22QDeferredSharedPointerIS_ERKN6QQmlJS15ContextualTypesEP4QSetI7QStringE(
    const QQmlJSScope::Ptr *self_,
    const QQmlJS::ContextualTypes *contextualTypes,
    QSet<QString> *usedTypes) {
  QQmlJSScope::resolveEnums(*self_, *contextualTypes, usedTypes);
}

//  void QQmlJSScope::resolveList(const QQmlJSScope::Ptr &self_, const
//      QQmlJSScope::ConstPtr &arrayType)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQmlJSScope11resolveListERK22QDeferredSharedPointerIS_ERKS0_IKS_E(
    const QQmlJSScope::Ptr *self_,
    const QQmlJSScope::ConstPtr *arrayType) {
  QQmlJSScope::resolveList(*self_, *arrayType);
}

//  void QQmlJSScope::resolveGroup(const QQmlJSScope::Ptr &self_, const
//      QQmlJSScope::ConstPtr &baseType, const QQmlJS::ContextualTypes
//      &contextualTypes, QSet<QString> *usedTypes)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQmlJSScope12resolveGroupERK22QDeferredSharedPointerIS_ERKS0_IKS_ERKN6QQmlJS15ContextualTypesEP4QSetI7QStringE(
    const QQmlJSScope::Ptr *self_,
    const QQmlJSScope::ConstPtr *baseType,
    const QQmlJS::ContextualTypes *contextualTypes,
    QSet<QString> *usedTypes) {
  QQmlJSScope::resolveGroup(*self_, *baseType, *contextualTypes, usedTypes);
}

//  QQmlJSScope::ConstPtr QQmlJSScope::nonCompositeBaseType(const
//      QQmlJSScope::ConstPtr &type)
extern "C" Q_DECL_EXPORT
QQmlJSScope::ConstPtr *ritual_ZN11QQmlJSScope20nonCompositeBaseTypeERK22QDeferredSharedPointerIKS_E(
    const QQmlJSScope::ConstPtr *type) {
  return new QQmlJSScope::ConstPtr(QQmlJSScope::nonCompositeBaseType(*type));
}

//  bool QQmlJSScope::isSameType(const QQmlJSScope::ConstPtr &otherScope)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QQmlJSScope10isSameTypeERK22QDeferredSharedPointerIKS_E(
    const QQmlJSScope *self,
    const QQmlJSScope::ConstPtr *otherScope) {
  return self->isSameType(*otherScope);
}

//  bool QQmlJSScope::inherits(const QQmlJSScope::ConstPtr &base) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QQmlJSScope8inheritsERK22QDeferredSharedPointerIKS_E(
    const QQmlJSScope *self,
    const QQmlJSScope::ConstPtr *base) {
  return self->inherits(*base);
}

//  bool QQmlJSScope::canAssign(const QQmlJSScope::ConstPtr &derived) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QQmlJSScope9canAssignERK22QDeferredSharedPointerIKS_E(
    const QQmlJSScope *self,
    const QQmlJSScope::ConstPtr *derived) {
  return self->canAssign(*derived);
}

//  QQmlSA::Element QQmlJSScope::createQQmlSAElement(const ConstPtr &a0)
extern "C" Q_DECL_EXPORT
QQmlSA::Element *ritual_ZN11QQmlJSScope19createQQmlSAElementERK22QDeferredSharedPointerIKS_E(
    const QQmlJSScope::ConstPtr *a0) {
  return new QQmlSA::Element(QQmlJSScope::createQQmlSAElement(*a0));
}

//  QQmlSA::Element QQmlJSScope::createQQmlSAElement(ConstPtr &&a0)
extern "C" Q_DECL_EXPORT
QQmlSA::Element *ritual_ZN11QQmlJSScope19createQQmlSAElementEO22QDeferredSharedPointerIKS_E(
    QQmlJSScope::ConstPtr *a0) {
  return new QQmlSA::Element(
      QQmlJSScope::createQQmlSAElement(
          std::move(*a0)));
}

//  const QQmlJSScope::ConstPtr &QQmlJSScope::scope(const QQmlSA::Element
//      &a0)
extern "C" Q_DECL_EXPORT
const QQmlJSScope::ConstPtr *ritual_ZN11QQmlJSScope5scopeERKN6QQmlSA7ElementE(
    const QQmlSA::Element *a0) {
  return &(QQmlJSScope::scope(*a0));
}

//  QTypeRevision QQmlJSScope::resolveType(const QQmlJSScope::Ptr &self_,
//      const QQmlJS::ContextualTypes &contextualTypes, QSet<QString>
//      *usedTypes)
extern "C" Q_DECL_EXPORT
QTypeRevision *ritual_ZN11QQmlJSScope11resolveTypeERK22QDeferredSharedPointerIS_ERKN6QQmlJS15ContextualTypesEP4QSetI7QStringE(
    const QQmlJSScope::Ptr *self_,
    const QQmlJS::ContextualTypes *contextualTypes,
    QSet<QString> *usedTypes) {
  return new QTypeRevision(
      QQmlJSScope::resolveType(
          *self_,
          *contextualTypes,
          usedTypes));
}

//  void QQmlJSScope::updateChildScope(const QQmlJSScope::Ptr &childScope,
//      const QQmlJSScope::Ptr &self_, const QQmlJS::ContextualTypes
//      &contextualTypes, QSet<QString> *usedTypes)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQmlJSScope16updateChildScopeERK22QDeferredSharedPointerIS_ES3_RKN6QQmlJS15ContextualTypesEP4QSetI7QStringE(
    const QQmlJSScope::Ptr *childScope,
    const QQmlJSScope::Ptr *self_,
    const QQmlJS::ContextualTypes *contextualTypes,
    QSet<QString> *usedTypes) {
  QQmlJSScope::updateChildScope(
      *childScope,
      *self_,
      *contextualTypes,
      usedTypes);
}

//  QQmlJSScope::~QQmlJSScope()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QQmlJSScopeD1Ev(QQmlJSScope *self) {
  delete self;
}

//  reads the data member QMultiHash<QString, QQmlJSMetaMethod>
//      QQmlJSScope::m_methods
extern "C" Q_DECL_EXPORT
QMultiHash<QString, QQmlJSMetaMethod> *ritual_get_11QQmlJSScope9m_methods(
    QQmlJSScope *self) {
  return &self->m_methods;
}

//  writes the data member QMultiHash<QString, QQmlJSMetaMethod>
//      QQmlJSScope::m_methods
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlJSScope9m_methods(
    QQmlJSScope *self,
    const QMultiHash<QString, QQmlJSMetaMethod> *value) {
  self->m_methods = *value;
}

//  reads the data member QMultiHash<QString, QQmlJSMetaPropertyBinding>
//      QQmlJSScope::m_propertyBindings
extern "C" Q_DECL_EXPORT
QMultiHash<QString, QQmlJSMetaPropertyBinding> *ritual_get_11QQmlJSScope18m_propertyBindings(
    QQmlJSScope *self) {
  return &self->m_propertyBindings;
}

//  writes the data member QMultiHash<QString, QQmlJSMetaPropertyBinding>
//      QQmlJSScope::m_propertyBindings
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlJSScope18m_propertyBindings(
    QQmlJSScope *self,
    const QMultiHash<QString, QQmlJSMetaPropertyBinding> *value) {
  self->m_propertyBindings = *value;
}

//  reads the data member QList<QmlIRCompatibilityBindingData>
//      QQmlJSScope::m_propertyBindingsArray
extern "C" Q_DECL_EXPORT
QList<QQmlJSScope::QmlIRCompatibilityBindingData> *ritual_get_11QQmlJSScope23m_propertyBindingsArray(
    QQmlJSScope *self) {
  return &self->m_propertyBindingsArray;
}

//  writes the data member QList<QmlIRCompatibilityBindingData>
//      QQmlJSScope::m_propertyBindingsArray
extern "C" Q_DECL_EXPORT
void ritual_set_11QQmlJSScope23m_propertyBindingsArray(
    QQmlJSScope *self,
    const QList<QQmlJSScope::QmlIRCompatibilityBindingData> *value) {
  self->m_propertyBindingsArray = *value;
}

//  a QQmlJSScope::Ptr a ritual of QQmlJSScope gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QQmlJSScope__QQmlJSScope_Ptr(QQmlJSScope::Ptr *self) {
  delete self;
}

//  a QQmlJSScope::ConstPtr a ritual of QQmlJSScope gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QQmlJSScope__QQmlJSScope_ConstPtr(
    QQmlJSScope::ConstPtr *self) {
  delete self;
}

//  a QHash<QString, QQmlJSScope::JavaScriptIdentifier> a ritual of
//      QQmlJSScope gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QQmlJSScope__QHash_QString_QQmlJSScope_JavaScriptIdentifier(
    QHash<QString, QQmlJSScope::JavaScriptIdentifier> *self) {
  delete self;
}

//  a std::pair<QMultiHash<QString,
//      QQmlJSMetaPropertyBinding>::const_iterator, QMultiHash<QString,
//      QQmlJSMetaPropertyBinding>::const_iterator> a ritual of QQmlJSScope
//      gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QQmlJSScope__std_pair_QMultiHash_QString_QQmlJSMetaPropertyBinding_const_iterator_QMultiHash_QString_QQmlJSMetaPropertyBinding_const_iterator(
    std::pair<QMultiHash<QString, QQmlJSMetaPropertyBinding>::const_iterator, QMultiHash<QString, QQmlJSMetaPropertyBinding>::const_iterator> *self) {
  delete self;
}

//  a QQmlJS::ChildScopesIterator a ritual of QQmlJSScope gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QQmlJSScope__QQmlJS_ChildScopesIterator(
    QQmlJS::ChildScopesIterator *self) {
  delete self;
}

//  a std::optional<QString> a ritual of QQmlJSScope gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QQmlJSScope__std_optional_QString(
    std::optional<QString> *self) {
  delete self;
}

//  a QQmlJSScope::InlineComponentOrDocumentRootName a ritual of QQmlJSScope
//      gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QQmlJSScope__QQmlJSScope_InlineComponentOrDocumentRootName(
    QQmlJSScope::InlineComponentOrDocumentRootName *self) {
  delete self;
}

//  a QList<QQmlJSScope::Ptr> a ritual of QQmlJSScope gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QQmlJSScope__QList_QQmlJSScope_Ptr(
    QList<QQmlJSScope::Ptr> *self) {
  delete self;
}

//  a QList<QQmlJSScope::ConstPtr> a ritual of QQmlJSScope gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QQmlJSScope__QList_QQmlJSScope_ConstPtr(
    QList<QQmlJSScope::ConstPtr> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlJSScope, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlJSScope() {
  return new QMetaType(QMetaType::fromType<QQmlJSScope>());
}
