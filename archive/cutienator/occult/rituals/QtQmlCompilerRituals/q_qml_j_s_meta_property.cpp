//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljsmetatypes_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtQmlCompiler/QtQmlCompiler>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlCompiler/private/qqmljsmetatypes_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtQml/QtQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQml/private/qqmljssourcelocation_p.h>
#include <QtQmlCompiler/private/qqmljsannotation_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qlist.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>
#include <QtCore/QSharedPointer>

//  QQmlJSMetaProperty::QQmlJSMetaProperty()
extern "C" Q_DECL_EXPORT
QQmlJSMetaProperty *ritual_ZN18QQmlJSMetaPropertyC1Ev() {
  return new QQmlJSMetaProperty();
}

//  void QQmlJSMetaProperty::setPropertyName(const QString &propertyName)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQmlJSMetaProperty15setPropertyNameERK7QString(
    QQmlJSMetaProperty *self,
    const QString *propertyName) {
  self->setPropertyName(*propertyName);
}

//  QString QQmlJSMetaProperty::propertyName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK18QQmlJSMetaProperty12propertyNameEv(
    const QQmlJSMetaProperty *self) {
  return new QString(self->propertyName());
}

//  void QQmlJSMetaProperty::setTypeName(const QString &typeName)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQmlJSMetaProperty11setTypeNameERK7QString(
    QQmlJSMetaProperty *self,
    const QString *typeName) {
  self->setTypeName(*typeName);
}

//  QString QQmlJSMetaProperty::typeName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK18QQmlJSMetaProperty8typeNameEv(
    const QQmlJSMetaProperty *self) {
  return new QString(self->typeName());
}

//  void QQmlJSMetaProperty::setRead(const QString &read)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQmlJSMetaProperty7setReadERK7QString(
    QQmlJSMetaProperty *self,
    const QString *read) {
  self->setRead(*read);
}

//  QString QQmlJSMetaProperty::read() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK18QQmlJSMetaProperty4readEv(
    const QQmlJSMetaProperty *self) {
  return new QString(self->read());
}

//  void QQmlJSMetaProperty::setWrite(const QString &write)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQmlJSMetaProperty8setWriteERK7QString(
    QQmlJSMetaProperty *self,
    const QString *write) {
  self->setWrite(*write);
}

//  QString QQmlJSMetaProperty::write() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK18QQmlJSMetaProperty5writeEv(
    const QQmlJSMetaProperty *self) {
  return new QString(self->write());
}

//  void QQmlJSMetaProperty::setReset(const QString &reset)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQmlJSMetaProperty8setResetERK7QString(
    QQmlJSMetaProperty *self,
    const QString *reset) {
  self->setReset(*reset);
}

//  QString QQmlJSMetaProperty::reset() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK18QQmlJSMetaProperty5resetEv(
    const QQmlJSMetaProperty *self) {
  return new QString(self->reset());
}

//  void QQmlJSMetaProperty::setBindable(const QString &bindable)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQmlJSMetaProperty11setBindableERK7QString(
    QQmlJSMetaProperty *self,
    const QString *bindable) {
  self->setBindable(*bindable);
}

//  QString QQmlJSMetaProperty::bindable() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK18QQmlJSMetaProperty8bindableEv(
    const QQmlJSMetaProperty *self) {
  return new QString(self->bindable());
}

//  void QQmlJSMetaProperty::setNotify(const QString &notify)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQmlJSMetaProperty9setNotifyERK7QString(
    QQmlJSMetaProperty *self,
    const QString *notify) {
  self->setNotify(*notify);
}

//  QString QQmlJSMetaProperty::notify() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK18QQmlJSMetaProperty6notifyEv(
    const QQmlJSMetaProperty *self) {
  return new QString(self->notify());
}

//  void QQmlJSMetaProperty::setPrivateClass(const QString &privateClass)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQmlJSMetaProperty15setPrivateClassERK7QString(
    QQmlJSMetaProperty *self,
    const QString *privateClass) {
  self->setPrivateClass(*privateClass);
}

//  QString QQmlJSMetaProperty::privateClass() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK18QQmlJSMetaProperty12privateClassEv(
    const QQmlJSMetaProperty *self) {
  return new QString(self->privateClass());
}

//  bool QQmlJSMetaProperty::isPrivate() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QQmlJSMetaProperty9isPrivateEv(
    const QQmlJSMetaProperty *self) {
  return self->isPrivate();
}

//  void QQmlJSMetaProperty::setType(const QDeferredSharedPointer<const
//      QQmlJSScope> &type)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQmlJSMetaProperty7setTypeERK22QDeferredSharedPointerIK11QQmlJSScopeE(
    QQmlJSMetaProperty *self,
    const QDeferredSharedPointer<const QQmlJSScope> *type) {
  self->setType(*type);
}

//  QDeferredSharedPointer<const QQmlJSScope> QQmlJSMetaProperty::type()
//      const
extern "C" Q_DECL_EXPORT
QDeferredSharedPointer<const QQmlJSScope> *ritual_ZNK18QQmlJSMetaProperty4typeEv(
    const QQmlJSMetaProperty *self) {
  return new QDeferredSharedPointer<const QQmlJSScope>(self->type());
}

//  void QQmlJSMetaProperty::setSourceLocation(const QQmlJS::SourceLocation
//      &newSourceLocation)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQmlJSMetaProperty17setSourceLocationERKN6QQmlJS14SourceLocationE(
    QQmlJSMetaProperty *self,
    const QQmlJS::SourceLocation *newSourceLocation) {
  self->setSourceLocation(*newSourceLocation);
}

//  QQmlJS::SourceLocation QQmlJSMetaProperty::sourceLocation() const
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_ZNK18QQmlJSMetaProperty14sourceLocationEv(
    const QQmlJSMetaProperty *self) {
  return new QQmlJS::SourceLocation(self->sourceLocation());
}

//  void QQmlJSMetaProperty::setAnnotations(const QList<QQmlJSAnnotation>
//      &annotation)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQmlJSMetaProperty14setAnnotationsERK5QListI16QQmlJSAnnotationE(
    QQmlJSMetaProperty *self,
    const QList<QQmlJSAnnotation> *annotation) {
  self->setAnnotations(*annotation);
}

//  const QList<QQmlJSAnnotation> &QQmlJSMetaProperty::annotations() const
extern "C" Q_DECL_EXPORT
QList<QQmlJSAnnotation> *ritual_ZNK18QQmlJSMetaProperty11annotationsEv(
    const QQmlJSMetaProperty *self) {
  return new QList<QQmlJSAnnotation>(self->annotations());
}

//  void QQmlJSMetaProperty::setIsList(bool isList)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQmlJSMetaProperty9setIsListEb(
    QQmlJSMetaProperty *self,
    bool isList) {
  self->setIsList(isList);
}

//  bool QQmlJSMetaProperty::isList() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QQmlJSMetaProperty6isListEv(
    const QQmlJSMetaProperty *self) {
  return self->isList();
}

//  void QQmlJSMetaProperty::setIsWritable(bool isWritable)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQmlJSMetaProperty13setIsWritableEb(
    QQmlJSMetaProperty *self,
    bool isWritable) {
  self->setIsWritable(isWritable);
}

//  bool QQmlJSMetaProperty::isWritable() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QQmlJSMetaProperty10isWritableEv(
    const QQmlJSMetaProperty *self) {
  return self->isWritable();
}

//  void QQmlJSMetaProperty::setIsPointer(bool isPointer)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQmlJSMetaProperty12setIsPointerEb(
    QQmlJSMetaProperty *self,
    bool isPointer) {
  self->setIsPointer(isPointer);
}

//  bool QQmlJSMetaProperty::isPointer() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QQmlJSMetaProperty9isPointerEv(
    const QQmlJSMetaProperty *self) {
  return self->isPointer();
}

//  void QQmlJSMetaProperty::setIsTypeConstant(bool isTypeConstant)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQmlJSMetaProperty17setIsTypeConstantEb(
    QQmlJSMetaProperty *self,
    bool isTypeConstant) {
  self->setIsTypeConstant(isTypeConstant);
}

//  bool QQmlJSMetaProperty::isTypeConstant() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QQmlJSMetaProperty14isTypeConstantEv(
    const QQmlJSMetaProperty *self) {
  return self->isTypeConstant();
}

//  void QQmlJSMetaProperty::setAliasExpression(const QString &aliasString)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQmlJSMetaProperty18setAliasExpressionERK7QString(
    QQmlJSMetaProperty *self,
    const QString *aliasString) {
  self->setAliasExpression(*aliasString);
}

//  QString QQmlJSMetaProperty::aliasExpression() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK18QQmlJSMetaProperty15aliasExpressionEv(
    const QQmlJSMetaProperty *self) {
  return new QString(self->aliasExpression());
}

//  bool QQmlJSMetaProperty::isAlias() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QQmlJSMetaProperty7isAliasEv(
    const QQmlJSMetaProperty *self) {
  return self->isAlias();
}

//  void QQmlJSMetaProperty::setAliasTargetName(const QString &name)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQmlJSMetaProperty18setAliasTargetNameERK7QString(
    QQmlJSMetaProperty *self,
    const QString *name) {
  self->setAliasTargetName(*name);
}

//  QString QQmlJSMetaProperty::aliasTargetName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK18QQmlJSMetaProperty15aliasTargetNameEv(
    const QQmlJSMetaProperty *self) {
  return new QString(self->aliasTargetName());
}

//  void QQmlJSMetaProperty::setAliasTargetScope(const QSharedPointer<const
//      QQmlJSScope> &scope)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQmlJSMetaProperty19setAliasTargetScopeERK14QSharedPointerIK11QQmlJSScopeE(
    QQmlJSMetaProperty *self,
    const QSharedPointer<const QQmlJSScope> *scope) {
  self->setAliasTargetScope(*scope);
}

//  QSharedPointer<const QQmlJSScope> QQmlJSMetaProperty::aliasTargetScope()
//      const
extern "C" Q_DECL_EXPORT
QSharedPointer<const QQmlJSScope> *ritual_ZNK18QQmlJSMetaProperty16aliasTargetScopeEv(
    const QQmlJSMetaProperty *self) {
  return new QSharedPointer<const QQmlJSScope>(self->aliasTargetScope());
}

//  void QQmlJSMetaProperty::setIsFinal(bool isFinal)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQmlJSMetaProperty10setIsFinalEb(
    QQmlJSMetaProperty *self,
    bool isFinal) {
  self->setIsFinal(isFinal);
}

//  bool QQmlJSMetaProperty::isFinal() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QQmlJSMetaProperty7isFinalEv(
    const QQmlJSMetaProperty *self) {
  return self->isFinal();
}

//  void QQmlJSMetaProperty::setIsOverride(bool isOverride)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQmlJSMetaProperty13setIsOverrideEb(
    QQmlJSMetaProperty *self,
    bool isOverride) {
  self->setIsOverride(isOverride);
}

//  bool QQmlJSMetaProperty::isOverride() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QQmlJSMetaProperty10isOverrideEv(
    const QQmlJSMetaProperty *self) {
  return self->isOverride();
}

//  void QQmlJSMetaProperty::setIsVirtual(bool isVirtual)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQmlJSMetaProperty12setIsVirtualEb(
    QQmlJSMetaProperty *self,
    bool isVirtual) {
  self->setIsVirtual(isVirtual);
}

//  bool QQmlJSMetaProperty::isVirtual() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QQmlJSMetaProperty9isVirtualEv(
    const QQmlJSMetaProperty *self) {
  return self->isVirtual();
}

//  void QQmlJSMetaProperty::setIsPropertyConstant(bool isPropertyConstant)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQmlJSMetaProperty21setIsPropertyConstantEb(
    QQmlJSMetaProperty *self,
    bool isPropertyConstant) {
  self->setIsPropertyConstant(isPropertyConstant);
}

//  bool QQmlJSMetaProperty::isPropertyConstant() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QQmlJSMetaProperty18isPropertyConstantEv(
    const QQmlJSMetaProperty *self) {
  return self->isPropertyConstant();
}

//  void QQmlJSMetaProperty::setRevision(int revision)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQmlJSMetaProperty11setRevisionEi(
    QQmlJSMetaProperty *self,
    int revision) {
  self->setRevision(revision);
}

//  int QQmlJSMetaProperty::revision() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK18QQmlJSMetaProperty8revisionEv(
    const QQmlJSMetaProperty *self) {
  return self->revision();
}

//  void QQmlJSMetaProperty::setIndex(int index)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQmlJSMetaProperty8setIndexEi(
    QQmlJSMetaProperty *self,
    int index) {
  self->setIndex(index);
}

//  int QQmlJSMetaProperty::index() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK18QQmlJSMetaProperty5indexEv(const QQmlJSMetaProperty *self) {
  return self->index();
}

//  bool QQmlJSMetaProperty::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QQmlJSMetaProperty7isValidEv(
    const QQmlJSMetaProperty *self) {
  return self->isValid();
}

//  bool operator==(const QQmlJSMetaProperty &a, const QQmlJSMetaProperty &b)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK18QQmlJSMetaPropertyS1_(
    const QQmlJSMetaProperty *a,
    const QQmlJSMetaProperty *b) {
  return operator==(*a, *b);
}

//  bool operator!=(const QQmlJSMetaProperty &a, const QQmlJSMetaProperty &b)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK18QQmlJSMetaPropertyS1_(
    const QQmlJSMetaProperty *a,
    const QQmlJSMetaProperty *b) {
  return operator!=(*a, *b);
}

//  QQmlJSMetaProperty::~QQmlJSMetaProperty()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QQmlJSMetaPropertyD1Ev(QQmlJSMetaProperty *self) {
  delete self;
}

//  QHash<QString, QQmlJSMetaProperty>: QHash<QString, QQmlJSMetaProperty>()
extern "C" Q_DECL_EXPORT
QHash<QString, QQmlJSMetaProperty> *ritual_map_make_QHash_QString_QQmlJSMetaProperty() {
  return new QHash<QString, QQmlJSMetaProperty>();
}

//  QHash<QString, QQmlJSMetaProperty>: insert(const Key &key, const T
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QHash_QString_QQmlJSMetaProperty(
    QHash<QString, QQmlJSMetaProperty> *self,
    const QString *key,
    const QQmlJSMetaProperty *value) {
  self->insert(*key, *value);
}

//  QHash<QString, QQmlJSMetaProperty>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QHash_QString_QQmlJSMetaProperty(
    const QHash<QString, QQmlJSMetaProperty> *self) {
  return self->size();
}

//  QHash<QString, QQmlJSMetaProperty>: the key at a place
extern "C" Q_DECL_EXPORT
QString *ritual_map_key_QHash_QString_QQmlJSMetaProperty(
    const QHash<QString, QQmlJSMetaProperty> *self,
    long long index) {
  return new QString(*std::next(self->keyBegin(), index));
}

//  QHash<QString, QQmlJSMetaProperty>: the value at a place
extern "C" Q_DECL_EXPORT
QQmlJSMetaProperty *ritual_map_value_QHash_QString_QQmlJSMetaProperty(
    const QHash<QString, QQmlJSMetaProperty> *self,
    long long index) {
  return new QQmlJSMetaProperty(*std::next(self->constBegin(), index));
}

//  QHash<QString, QQmlJSMetaProperty>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QHash_QString_QQmlJSMetaProperty(
    const QHash<QString, QQmlJSMetaProperty> *self,
    const QString *key) {
  return self->contains(*key);
}

//  QHash<QString, QQmlJSMetaProperty>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
QQmlJSMetaProperty *ritual_map_get_QHash_QString_QQmlJSMetaProperty(
    const QHash<QString, QQmlJSMetaProperty> *self,
    const QString *key) {
  return new QQmlJSMetaProperty(self->value(*key));
}

//  QHash<QString, QQmlJSMetaProperty>: ~QHash()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QHash_QString_QQmlJSMetaProperty(
    QHash<QString, QQmlJSMetaProperty> *self) {
  delete self;
}

//  a QDeferredSharedPointer<const QQmlJSScope> a ritual of
//      QQmlJSMetaProperty gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QQmlJSMetaProperty__QDeferredSharedPointer_const_QQmlJSScope(
    QDeferredSharedPointer<const QQmlJSScope> *self) {
  delete self;
}

//  a QSharedPointer<const QQmlJSScope> a ritual of QQmlJSMetaProperty gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QQmlJSMetaProperty__QSharedPointer_const_QQmlJSScope(
    QSharedPointer<const QQmlJSScope> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlJSMetaProperty::QQmlJSMetaProperty(const QQmlJSMetaProperty &other)
extern "C" Q_DECL_EXPORT
QQmlJSMetaProperty *ritual_ZN18QQmlJSMetaPropertyC1ERKS_(
    const QQmlJSMetaProperty *other) {
  return new QQmlJSMetaProperty(*other);
}

//  reads the data member QString QQmlJSMetaProperty::m_propertyName
extern "C" Q_DECL_EXPORT
QString *ritual_get_18QQmlJSMetaProperty14m_propertyName(
    QQmlJSMetaProperty *self) {
  return new QString(self->m_propertyName);
}

//  writes the data member QString QQmlJSMetaProperty::m_propertyName
extern "C" Q_DECL_EXPORT
void ritual_set_18QQmlJSMetaProperty14m_propertyName(
    QQmlJSMetaProperty *self,
    const QString *value) {
  self->m_propertyName = *value;
}

//  reads the data member QString QQmlJSMetaProperty::m_typeName
extern "C" Q_DECL_EXPORT
QString *ritual_get_18QQmlJSMetaProperty10m_typeName(
    QQmlJSMetaProperty *self) {
  return new QString(self->m_typeName);
}

//  writes the data member QString QQmlJSMetaProperty::m_typeName
extern "C" Q_DECL_EXPORT
void ritual_set_18QQmlJSMetaProperty10m_typeName(
    QQmlJSMetaProperty *self,
    const QString *value) {
  self->m_typeName = *value;
}

//  reads the data member QString QQmlJSMetaProperty::m_read
extern "C" Q_DECL_EXPORT
QString *ritual_get_18QQmlJSMetaProperty6m_read(QQmlJSMetaProperty *self) {
  return new QString(self->m_read);
}

//  writes the data member QString QQmlJSMetaProperty::m_read
extern "C" Q_DECL_EXPORT
void ritual_set_18QQmlJSMetaProperty6m_read(
    QQmlJSMetaProperty *self,
    const QString *value) {
  self->m_read = *value;
}

//  reads the data member QString QQmlJSMetaProperty::m_write
extern "C" Q_DECL_EXPORT
QString *ritual_get_18QQmlJSMetaProperty7m_write(QQmlJSMetaProperty *self) {
  return new QString(self->m_write);
}

//  writes the data member QString QQmlJSMetaProperty::m_write
extern "C" Q_DECL_EXPORT
void ritual_set_18QQmlJSMetaProperty7m_write(
    QQmlJSMetaProperty *self,
    const QString *value) {
  self->m_write = *value;
}

//  reads the data member QString QQmlJSMetaProperty::m_reset
extern "C" Q_DECL_EXPORT
QString *ritual_get_18QQmlJSMetaProperty7m_reset(QQmlJSMetaProperty *self) {
  return new QString(self->m_reset);
}

//  writes the data member QString QQmlJSMetaProperty::m_reset
extern "C" Q_DECL_EXPORT
void ritual_set_18QQmlJSMetaProperty7m_reset(
    QQmlJSMetaProperty *self,
    const QString *value) {
  self->m_reset = *value;
}

//  reads the data member QString QQmlJSMetaProperty::m_bindable
extern "C" Q_DECL_EXPORT
QString *ritual_get_18QQmlJSMetaProperty10m_bindable(
    QQmlJSMetaProperty *self) {
  return new QString(self->m_bindable);
}

//  writes the data member QString QQmlJSMetaProperty::m_bindable
extern "C" Q_DECL_EXPORT
void ritual_set_18QQmlJSMetaProperty10m_bindable(
    QQmlJSMetaProperty *self,
    const QString *value) {
  self->m_bindable = *value;
}

//  reads the data member QString QQmlJSMetaProperty::m_notify
extern "C" Q_DECL_EXPORT
QString *ritual_get_18QQmlJSMetaProperty8m_notify(QQmlJSMetaProperty *self) {
  return new QString(self->m_notify);
}

//  writes the data member QString QQmlJSMetaProperty::m_notify
extern "C" Q_DECL_EXPORT
void ritual_set_18QQmlJSMetaProperty8m_notify(
    QQmlJSMetaProperty *self,
    const QString *value) {
  self->m_notify = *value;
}

//  reads the data member QString QQmlJSMetaProperty::m_privateClass
extern "C" Q_DECL_EXPORT
QString *ritual_get_18QQmlJSMetaProperty14m_privateClass(
    QQmlJSMetaProperty *self) {
  return new QString(self->m_privateClass);
}

//  writes the data member QString QQmlJSMetaProperty::m_privateClass
extern "C" Q_DECL_EXPORT
void ritual_set_18QQmlJSMetaProperty14m_privateClass(
    QQmlJSMetaProperty *self,
    const QString *value) {
  self->m_privateClass = *value;
}

//  reads the data member QString QQmlJSMetaProperty::m_aliasExpr
extern "C" Q_DECL_EXPORT
QString *ritual_get_18QQmlJSMetaProperty11m_aliasExpr(
    QQmlJSMetaProperty *self) {
  return new QString(self->m_aliasExpr);
}

//  writes the data member QString QQmlJSMetaProperty::m_aliasExpr
extern "C" Q_DECL_EXPORT
void ritual_set_18QQmlJSMetaProperty11m_aliasExpr(
    QQmlJSMetaProperty *self,
    const QString *value) {
  self->m_aliasExpr = *value;
}

//  reads the data member QString QQmlJSMetaProperty::m_aliasTargetName
extern "C" Q_DECL_EXPORT
QString *ritual_get_18QQmlJSMetaProperty17m_aliasTargetName(
    QQmlJSMetaProperty *self) {
  return new QString(self->m_aliasTargetName);
}

//  writes the data member QString QQmlJSMetaProperty::m_aliasTargetName
extern "C" Q_DECL_EXPORT
void ritual_set_18QQmlJSMetaProperty17m_aliasTargetName(
    QQmlJSMetaProperty *self,
    const QString *value) {
  self->m_aliasTargetName = *value;
}

//  reads the data member QQmlJS::SourceLocation
//      QQmlJSMetaProperty::m_sourceLocation
extern "C" Q_DECL_EXPORT
QQmlJS::SourceLocation *ritual_get_18QQmlJSMetaProperty16m_sourceLocation(
    QQmlJSMetaProperty *self) {
  return &self->m_sourceLocation;
}

//  writes the data member QQmlJS::SourceLocation
//      QQmlJSMetaProperty::m_sourceLocation
extern "C" Q_DECL_EXPORT
void ritual_set_18QQmlJSMetaProperty16m_sourceLocation(
    QQmlJSMetaProperty *self,
    const QQmlJS::SourceLocation *value) {
  self->m_sourceLocation = *value;
}

//  reads the data member QList<QQmlJSAnnotation>
//      QQmlJSMetaProperty::m_annotations
extern "C" Q_DECL_EXPORT
QList<QQmlJSAnnotation> *ritual_get_18QQmlJSMetaProperty13m_annotations(
    QQmlJSMetaProperty *self) {
  return &self->m_annotations;
}

//  writes the data member QList<QQmlJSAnnotation>
//      QQmlJSMetaProperty::m_annotations
extern "C" Q_DECL_EXPORT
void ritual_set_18QQmlJSMetaProperty13m_annotations(
    QQmlJSMetaProperty *self,
    const QList<QQmlJSAnnotation> *value) {
  self->m_annotations = *value;
}

//  reads the data member bool QQmlJSMetaProperty::m_isList
extern "C" Q_DECL_EXPORT
bool ritual_get_18QQmlJSMetaProperty8m_isList(QQmlJSMetaProperty *self) {
  return self->m_isList;
}

//  writes the data member bool QQmlJSMetaProperty::m_isList
extern "C" Q_DECL_EXPORT
void ritual_set_18QQmlJSMetaProperty8m_isList(
    QQmlJSMetaProperty *self,
    bool value) {
  self->m_isList = value;
}

//  reads the data member bool QQmlJSMetaProperty::m_isWritable
extern "C" Q_DECL_EXPORT
bool ritual_get_18QQmlJSMetaProperty12m_isWritable(
    QQmlJSMetaProperty *self) {
  return self->m_isWritable;
}

//  writes the data member bool QQmlJSMetaProperty::m_isWritable
extern "C" Q_DECL_EXPORT
void ritual_set_18QQmlJSMetaProperty12m_isWritable(
    QQmlJSMetaProperty *self,
    bool value) {
  self->m_isWritable = value;
}

//  reads the data member bool QQmlJSMetaProperty::m_isPointer
extern "C" Q_DECL_EXPORT
bool ritual_get_18QQmlJSMetaProperty11m_isPointer(QQmlJSMetaProperty *self) {
  return self->m_isPointer;
}

//  writes the data member bool QQmlJSMetaProperty::m_isPointer
extern "C" Q_DECL_EXPORT
void ritual_set_18QQmlJSMetaProperty11m_isPointer(
    QQmlJSMetaProperty *self,
    bool value) {
  self->m_isPointer = value;
}

//  reads the data member bool QQmlJSMetaProperty::m_isTypeConstant
extern "C" Q_DECL_EXPORT
bool ritual_get_18QQmlJSMetaProperty16m_isTypeConstant(
    QQmlJSMetaProperty *self) {
  return self->m_isTypeConstant;
}

//  writes the data member bool QQmlJSMetaProperty::m_isTypeConstant
extern "C" Q_DECL_EXPORT
void ritual_set_18QQmlJSMetaProperty16m_isTypeConstant(
    QQmlJSMetaProperty *self,
    bool value) {
  self->m_isTypeConstant = value;
}

//  reads the data member bool QQmlJSMetaProperty::m_isFinal
extern "C" Q_DECL_EXPORT
bool ritual_get_18QQmlJSMetaProperty9m_isFinal(QQmlJSMetaProperty *self) {
  return self->m_isFinal;
}

//  writes the data member bool QQmlJSMetaProperty::m_isFinal
extern "C" Q_DECL_EXPORT
void ritual_set_18QQmlJSMetaProperty9m_isFinal(
    QQmlJSMetaProperty *self,
    bool value) {
  self->m_isFinal = value;
}

//  reads the data member bool QQmlJSMetaProperty::m_isVirtual
extern "C" Q_DECL_EXPORT
bool ritual_get_18QQmlJSMetaProperty11m_isVirtual(QQmlJSMetaProperty *self) {
  return self->m_isVirtual;
}

//  writes the data member bool QQmlJSMetaProperty::m_isVirtual
extern "C" Q_DECL_EXPORT
void ritual_set_18QQmlJSMetaProperty11m_isVirtual(
    QQmlJSMetaProperty *self,
    bool value) {
  self->m_isVirtual = value;
}

//  reads the data member bool QQmlJSMetaProperty::m_isOverride
extern "C" Q_DECL_EXPORT
bool ritual_get_18QQmlJSMetaProperty12m_isOverride(
    QQmlJSMetaProperty *self) {
  return self->m_isOverride;
}

//  writes the data member bool QQmlJSMetaProperty::m_isOverride
extern "C" Q_DECL_EXPORT
void ritual_set_18QQmlJSMetaProperty12m_isOverride(
    QQmlJSMetaProperty *self,
    bool value) {
  self->m_isOverride = value;
}

//  reads the data member bool QQmlJSMetaProperty::m_isPropertyConstant
extern "C" Q_DECL_EXPORT
bool ritual_get_18QQmlJSMetaProperty20m_isPropertyConstant(
    QQmlJSMetaProperty *self) {
  return self->m_isPropertyConstant;
}

//  writes the data member bool QQmlJSMetaProperty::m_isPropertyConstant
extern "C" Q_DECL_EXPORT
void ritual_set_18QQmlJSMetaProperty20m_isPropertyConstant(
    QQmlJSMetaProperty *self,
    bool value) {
  self->m_isPropertyConstant = value;
}

//  reads the data member int QQmlJSMetaProperty::m_revision
extern "C" Q_DECL_EXPORT
int ritual_get_18QQmlJSMetaProperty10m_revision(QQmlJSMetaProperty *self) {
  return self->m_revision;
}

//  writes the data member int QQmlJSMetaProperty::m_revision
extern "C" Q_DECL_EXPORT
void ritual_set_18QQmlJSMetaProperty10m_revision(
    QQmlJSMetaProperty *self,
    int value) {
  self->m_revision = value;
}

//  reads the data member int QQmlJSMetaProperty::m_index
extern "C" Q_DECL_EXPORT
int ritual_get_18QQmlJSMetaProperty7m_index(QQmlJSMetaProperty *self) {
  return self->m_index;
}

//  writes the data member int QQmlJSMetaProperty::m_index
extern "C" Q_DECL_EXPORT
void ritual_set_18QQmlJSMetaProperty7m_index(
    QQmlJSMetaProperty *self,
    int value) {
  self->m_index = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlJSMetaProperty, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlJSMetaProperty() {
  return new QMetaType(QMetaType::fromType<QQmlJSMetaProperty>());
}

//  the QMetaType of QHash<QString, QQmlJSMetaProperty>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QHash_QString_QQmlJSMetaProperty() {
  return new QMetaType(QMetaType::fromType<QHash<QString, QQmlJSMetaProperty>>());
}

//  the QMetaAssociation of QHash<QString, QQmlJSMetaProperty>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QHash_QString_QQmlJSMetaProperty() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QHash<QString, QQmlJSMetaProperty>>());
}
