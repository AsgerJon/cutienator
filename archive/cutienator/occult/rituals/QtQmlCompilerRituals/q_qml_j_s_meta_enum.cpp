//  Written by dev_tooling.RitualGenerator from the records of
//  QtQmlCompiler/6.12.0/QtQmlCompiler/private/qqmljsmetatypes_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtQmlCompiler/QtQmlCompiler>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlCompiler/private/qqmljsmetatypes_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qlist.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>
#include <QtCore/QList>
#include <QtCore/QSharedPointer>

//  QQmlJSMetaEnum::QQmlJSMetaEnum()
extern "C" Q_DECL_EXPORT
QQmlJSMetaEnum *ritual_ZN14QQmlJSMetaEnumC1Ev() {
  return new QQmlJSMetaEnum();
}

//  QQmlJSMetaEnum::QQmlJSMetaEnum(QString name)
extern "C" Q_DECL_EXPORT
QQmlJSMetaEnum *ritual_ZN14QQmlJSMetaEnumC1E7QString(const QString *name) {
  return new QQmlJSMetaEnum(*name);
}

//  bool QQmlJSMetaEnum::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK14QQmlJSMetaEnum7isValidEv(const QQmlJSMetaEnum *self) {
  return self->isValid();
}

//  QString QQmlJSMetaEnum::name() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK14QQmlJSMetaEnum4nameEv(const QQmlJSMetaEnum *self) {
  return new QString(self->name());
}

//  void QQmlJSMetaEnum::setName(const QString &name)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQmlJSMetaEnum7setNameERK7QString(
    QQmlJSMetaEnum *self,
    const QString *name) {
  self->setName(*name);
}

//  QString QQmlJSMetaEnum::alias() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK14QQmlJSMetaEnum5aliasEv(const QQmlJSMetaEnum *self) {
  return new QString(self->alias());
}

//  void QQmlJSMetaEnum::setAlias(const QString &alias)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQmlJSMetaEnum8setAliasERK7QString(
    QQmlJSMetaEnum *self,
    const QString *alias) {
  self->setAlias(*alias);
}

//  bool QQmlJSMetaEnum::isFlag() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK14QQmlJSMetaEnum6isFlagEv(const QQmlJSMetaEnum *self) {
  return self->isFlag();
}

//  void QQmlJSMetaEnum::setIsFlag(bool isFlag)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQmlJSMetaEnum9setIsFlagEb(
    QQmlJSMetaEnum *self,
    bool isFlag) {
  self->setIsFlag(isFlag);
}

//  bool QQmlJSMetaEnum::isScoped() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK14QQmlJSMetaEnum8isScopedEv(const QQmlJSMetaEnum *self) {
  return self->isScoped();
}

//  void QQmlJSMetaEnum::setIsScoped(bool v)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQmlJSMetaEnum11setIsScopedEb(QQmlJSMetaEnum *self, bool v) {
  self->setIsScoped(v);
}

//  bool QQmlJSMetaEnum::isQml() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK14QQmlJSMetaEnum5isQmlEv(const QQmlJSMetaEnum *self) {
  return self->isQml();
}

//  void QQmlJSMetaEnum::setIsQml(bool v)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQmlJSMetaEnum8setIsQmlEb(QQmlJSMetaEnum *self, bool v) {
  self->setIsQml(v);
}

//  void QQmlJSMetaEnum::addKey(const QString &key)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQmlJSMetaEnum6addKeyERK7QString(
    QQmlJSMetaEnum *self,
    const QString *key) {
  self->addKey(*key);
}

//  QStringList QQmlJSMetaEnum::keys() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK14QQmlJSMetaEnum4keysEv(
    const QQmlJSMetaEnum *self) {
  return new QList<QString>(self->keys());
}

//  void QQmlJSMetaEnum::addValue(int value)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQmlJSMetaEnum8addValueEi(QQmlJSMetaEnum *self, int value) {
  self->addValue(value);
}

//  QList<int> QQmlJSMetaEnum::values() const
extern "C" Q_DECL_EXPORT
QList<int> *ritual_ZNK14QQmlJSMetaEnum6valuesEv(const QQmlJSMetaEnum *self) {
  return new QList<int>(self->values());
}

//  bool QQmlJSMetaEnum::hasValues() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK14QQmlJSMetaEnum9hasValuesEv(const QQmlJSMetaEnum *self) {
  return self->hasValues();
}

//  int QQmlJSMetaEnum::value(const QString &key) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK14QQmlJSMetaEnum5valueERK7QString(
    const QQmlJSMetaEnum *self,
    const QString *key) {
  return self->value(*key);
}

//  bool QQmlJSMetaEnum::hasKey(const QString &key) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK14QQmlJSMetaEnum6hasKeyERK7QString(
    const QQmlJSMetaEnum *self,
    const QString *key) {
  return self->hasKey(*key);
}

//  QString QQmlJSMetaEnum::typeName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK14QQmlJSMetaEnum8typeNameEv(const QQmlJSMetaEnum *self) {
  return new QString(self->typeName());
}

//  void QQmlJSMetaEnum::setTypeName(const QString &typeName)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQmlJSMetaEnum11setTypeNameERK7QString(
    QQmlJSMetaEnum *self,
    const QString *typeName) {
  self->setTypeName(*typeName);
}

//  QSharedPointer<const QQmlJSScope> QQmlJSMetaEnum::type() const
extern "C" Q_DECL_EXPORT
QSharedPointer<const QQmlJSScope> *ritual_ZNK14QQmlJSMetaEnum4typeEv(
    const QQmlJSMetaEnum *self) {
  return new QSharedPointer<const QQmlJSScope>(self->type());
}

//  void QQmlJSMetaEnum::setType(const QSharedPointer<const QQmlJSScope>
//      &type)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQmlJSMetaEnum7setTypeERK14QSharedPointerIK11QQmlJSScopeE(
    QQmlJSMetaEnum *self,
    const QSharedPointer<const QQmlJSScope> *type) {
  self->setType(*type);
}

//  int QQmlJSMetaEnum::lineNumber() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK14QQmlJSMetaEnum10lineNumberEv(const QQmlJSMetaEnum *self) {
  return self->lineNumber();
}

//  void QQmlJSMetaEnum::setLineNumber(int lineNumber)
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQmlJSMetaEnum13setLineNumberEi(
    QQmlJSMetaEnum *self,
    int lineNumber) {
  self->setLineNumber(lineNumber);
}

//  bool operator==(const QQmlJSMetaEnum &a, const QQmlJSMetaEnum &b)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK14QQmlJSMetaEnumS1_(
    const QQmlJSMetaEnum *a,
    const QQmlJSMetaEnum *b) {
  return operator==(*a, *b);
}

//  bool operator!=(const QQmlJSMetaEnum &a, const QQmlJSMetaEnum &b)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK14QQmlJSMetaEnumS1_(
    const QQmlJSMetaEnum *a,
    const QQmlJSMetaEnum *b) {
  return operator!=(*a, *b);
}

//  QQmlJSMetaEnum::~QQmlJSMetaEnum()
extern "C" Q_DECL_EXPORT
void ritual_ZN14QQmlJSMetaEnumD1Ev(QQmlJSMetaEnum *self) {
  delete self;
}

//  QHash<QString, QQmlJSMetaEnum>: QHash<QString, QQmlJSMetaEnum>()
extern "C" Q_DECL_EXPORT
QHash<QString, QQmlJSMetaEnum> *ritual_map_make_QHash_QString_QQmlJSMetaEnum() {
  return new QHash<QString, QQmlJSMetaEnum>();
}

//  QHash<QString, QQmlJSMetaEnum>: insert(const Key &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QHash_QString_QQmlJSMetaEnum(
    QHash<QString, QQmlJSMetaEnum> *self,
    const QString *key,
    const QQmlJSMetaEnum *value) {
  self->insert(*key, *value);
}

//  QHash<QString, QQmlJSMetaEnum>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QHash_QString_QQmlJSMetaEnum(
    const QHash<QString, QQmlJSMetaEnum> *self) {
  return self->size();
}

//  QHash<QString, QQmlJSMetaEnum>: the key at a place
extern "C" Q_DECL_EXPORT
QString *ritual_map_key_QHash_QString_QQmlJSMetaEnum(
    const QHash<QString, QQmlJSMetaEnum> *self,
    long long index) {
  return new QString(*std::next(self->keyBegin(), index));
}

//  QHash<QString, QQmlJSMetaEnum>: the value at a place
extern "C" Q_DECL_EXPORT
QQmlJSMetaEnum *ritual_map_value_QHash_QString_QQmlJSMetaEnum(
    const QHash<QString, QQmlJSMetaEnum> *self,
    long long index) {
  return new QQmlJSMetaEnum(*std::next(self->constBegin(), index));
}

//  QHash<QString, QQmlJSMetaEnum>: contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QHash_QString_QQmlJSMetaEnum(
    const QHash<QString, QQmlJSMetaEnum> *self,
    const QString *key) {
  return self->contains(*key);
}

//  QHash<QString, QQmlJSMetaEnum>: value(const Key &key) const
extern "C" Q_DECL_EXPORT
QQmlJSMetaEnum *ritual_map_get_QHash_QString_QQmlJSMetaEnum(
    const QHash<QString, QQmlJSMetaEnum> *self,
    const QString *key) {
  return new QQmlJSMetaEnum(self->value(*key));
}

//  QHash<QString, QQmlJSMetaEnum>: ~QHash()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QHash_QString_QQmlJSMetaEnum(
    QHash<QString, QQmlJSMetaEnum> *self) {
  delete self;
}

//  a QList<int> a ritual of QQmlJSMetaEnum gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QQmlJSMetaEnum__QList_int(QList<int> *self) {
  delete self;
}

//  a QSharedPointer<const QQmlJSScope> a ritual of QQmlJSMetaEnum gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QQmlJSMetaEnum__QSharedPointer_const_QQmlJSScope(
    QSharedPointer<const QQmlJSScope> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlJSMetaEnum::QQmlJSMetaEnum(const QQmlJSMetaEnum &other)
extern "C" Q_DECL_EXPORT
QQmlJSMetaEnum *ritual_ZN14QQmlJSMetaEnumC1ERKS_(
    const QQmlJSMetaEnum *other) {
  return new QQmlJSMetaEnum(*other);
}

//  reads the data member QStringList QQmlJSMetaEnum::m_keys
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_get_14QQmlJSMetaEnum6m_keys(QQmlJSMetaEnum *self) {
  return &self->m_keys;
}

//  writes the data member QStringList QQmlJSMetaEnum::m_keys
extern "C" Q_DECL_EXPORT
void ritual_set_14QQmlJSMetaEnum6m_keys(
    QQmlJSMetaEnum *self,
    const QList<QString> *value) {
  self->m_keys = *value;
}

//  reads the data member QList<int> QQmlJSMetaEnum::m_values
extern "C" Q_DECL_EXPORT
QList<int> *ritual_get_14QQmlJSMetaEnum8m_values(QQmlJSMetaEnum *self) {
  return &self->m_values;
}

//  writes the data member QList<int> QQmlJSMetaEnum::m_values
extern "C" Q_DECL_EXPORT
void ritual_set_14QQmlJSMetaEnum8m_values(
    QQmlJSMetaEnum *self,
    const QList<int> *value) {
  self->m_values = *value;
}

//  reads the data member QString QQmlJSMetaEnum::m_name
extern "C" Q_DECL_EXPORT
QString *ritual_get_14QQmlJSMetaEnum6m_name(QQmlJSMetaEnum *self) {
  return new QString(self->m_name);
}

//  writes the data member QString QQmlJSMetaEnum::m_name
extern "C" Q_DECL_EXPORT
void ritual_set_14QQmlJSMetaEnum6m_name(
    QQmlJSMetaEnum *self,
    const QString *value) {
  self->m_name = *value;
}

//  reads the data member QString QQmlJSMetaEnum::m_alias
extern "C" Q_DECL_EXPORT
QString *ritual_get_14QQmlJSMetaEnum7m_alias(QQmlJSMetaEnum *self) {
  return new QString(self->m_alias);
}

//  writes the data member QString QQmlJSMetaEnum::m_alias
extern "C" Q_DECL_EXPORT
void ritual_set_14QQmlJSMetaEnum7m_alias(
    QQmlJSMetaEnum *self,
    const QString *value) {
  self->m_alias = *value;
}

//  reads the data member QString QQmlJSMetaEnum::m_typeName
extern "C" Q_DECL_EXPORT
QString *ritual_get_14QQmlJSMetaEnum10m_typeName(QQmlJSMetaEnum *self) {
  return new QString(self->m_typeName);
}

//  writes the data member QString QQmlJSMetaEnum::m_typeName
extern "C" Q_DECL_EXPORT
void ritual_set_14QQmlJSMetaEnum10m_typeName(
    QQmlJSMetaEnum *self,
    const QString *value) {
  self->m_typeName = *value;
}

//  reads the data member int QQmlJSMetaEnum::m_lineNumber
extern "C" Q_DECL_EXPORT
int ritual_get_14QQmlJSMetaEnum12m_lineNumber(QQmlJSMetaEnum *self) {
  return self->m_lineNumber;
}

//  writes the data member int QQmlJSMetaEnum::m_lineNumber
extern "C" Q_DECL_EXPORT
void ritual_set_14QQmlJSMetaEnum12m_lineNumber(
    QQmlJSMetaEnum *self,
    int value) {
  self->m_lineNumber = value;
}

//  reads the data member bool QQmlJSMetaEnum::m_isFlag
extern "C" Q_DECL_EXPORT
bool ritual_get_14QQmlJSMetaEnum8m_isFlag(QQmlJSMetaEnum *self) {
  return self->m_isFlag;
}

//  writes the data member bool QQmlJSMetaEnum::m_isFlag
extern "C" Q_DECL_EXPORT
void ritual_set_14QQmlJSMetaEnum8m_isFlag(QQmlJSMetaEnum *self, bool value) {
  self->m_isFlag = value;
}

//  reads the data member bool QQmlJSMetaEnum::m_isScoped
extern "C" Q_DECL_EXPORT
bool ritual_get_14QQmlJSMetaEnum10m_isScoped(QQmlJSMetaEnum *self) {
  return self->m_isScoped;
}

//  writes the data member bool QQmlJSMetaEnum::m_isScoped
extern "C" Q_DECL_EXPORT
void ritual_set_14QQmlJSMetaEnum10m_isScoped(
    QQmlJSMetaEnum *self,
    bool value) {
  self->m_isScoped = value;
}

//  reads the data member bool QQmlJSMetaEnum::m_isQml
extern "C" Q_DECL_EXPORT
bool ritual_get_14QQmlJSMetaEnum7m_isQml(QQmlJSMetaEnum *self) {
  return self->m_isQml;
}

//  writes the data member bool QQmlJSMetaEnum::m_isQml
extern "C" Q_DECL_EXPORT
void ritual_set_14QQmlJSMetaEnum7m_isQml(QQmlJSMetaEnum *self, bool value) {
  self->m_isQml = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlJSMetaEnum, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlJSMetaEnum() {
  return new QMetaType(QMetaType::fromType<QQmlJSMetaEnum>());
}

//  the QMetaType of QHash<QString, QQmlJSMetaEnum>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QHash_QString_QQmlJSMetaEnum() {
  return new QMetaType(QMetaType::fromType<QHash<QString, QQmlJSMetaEnum>>());
}

//  the QMetaAssociation of QHash<QString, QQmlJSMetaEnum>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QHash_QString_QQmlJSMetaEnum() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QHash<QString, QQmlJSMetaEnum>>());
}
