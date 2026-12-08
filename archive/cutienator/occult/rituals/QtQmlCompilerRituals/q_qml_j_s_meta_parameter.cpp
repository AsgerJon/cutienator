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
#include <QtCore/QString>
#include <QtCore/QWeakPointer>
#include <QtCore/QSharedPointer>

//  QQmlJSMetaParameter::QQmlJSMetaParameter(QString name, QString typeName,
//      Constness typeQualifier, QWeakPointer<const QQmlJSScope> type)
extern "C" Q_DECL_EXPORT
QQmlJSMetaParameter *ritual_ZN19QQmlJSMetaParameterC1E7QStringS0_NS_9ConstnessE12QWeakPointerIK11QQmlJSScopeE(
    const QString *name,
    const QString *typeName,
    QQmlJSMetaParameter::Constness typeQualifier,
    const QWeakPointer<const QQmlJSScope> *type) {
  return new QQmlJSMetaParameter(*name, *typeName, typeQualifier, *type);
}

//  QString QQmlJSMetaParameter::name() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK19QQmlJSMetaParameter4nameEv(
    const QQmlJSMetaParameter *self) {
  return new QString(self->name());
}

//  void QQmlJSMetaParameter::setName(const QString &name)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQmlJSMetaParameter7setNameERK7QString(
    QQmlJSMetaParameter *self,
    const QString *name) {
  self->setName(*name);
}

//  QString QQmlJSMetaParameter::typeName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK19QQmlJSMetaParameter8typeNameEv(
    const QQmlJSMetaParameter *self) {
  return new QString(self->typeName());
}

//  void QQmlJSMetaParameter::setTypeName(const QString &typeName)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQmlJSMetaParameter11setTypeNameERK7QString(
    QQmlJSMetaParameter *self,
    const QString *typeName) {
  self->setTypeName(*typeName);
}

//  QSharedPointer<const QQmlJSScope> QQmlJSMetaParameter::type() const
extern "C" Q_DECL_EXPORT
QSharedPointer<const QQmlJSScope> *ritual_ZNK19QQmlJSMetaParameter4typeEv(
    const QQmlJSMetaParameter *self) {
  return new QSharedPointer<const QQmlJSScope>(self->type());
}

//  void QQmlJSMetaParameter::setType(QWeakPointer<const QQmlJSScope> type)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQmlJSMetaParameter7setTypeE12QWeakPointerIK11QQmlJSScopeE(
    QQmlJSMetaParameter *self,
    const QWeakPointer<const QQmlJSScope> *type) {
  self->setType(*type);
}

//  Constness QQmlJSMetaParameter::typeQualifier() const
extern "C" Q_DECL_EXPORT
QQmlJSMetaParameter::Constness ritual_ZNK19QQmlJSMetaParameter13typeQualifierEv(
    const QQmlJSMetaParameter *self) {
  return self->typeQualifier();
}

//  void QQmlJSMetaParameter::setTypeQualifier(Constness typeQualifier)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQmlJSMetaParameter16setTypeQualifierENS_9ConstnessE(
    QQmlJSMetaParameter *self,
    QQmlJSMetaParameter::Constness typeQualifier) {
  self->setTypeQualifier(typeQualifier);
}

//  bool QQmlJSMetaParameter::isPointer() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK19QQmlJSMetaParameter9isPointerEv(
    const QQmlJSMetaParameter *self) {
  return self->isPointer();
}

//  void QQmlJSMetaParameter::setIsPointer(bool isPointer)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQmlJSMetaParameter12setIsPointerEb(
    QQmlJSMetaParameter *self,
    bool isPointer) {
  self->setIsPointer(isPointer);
}

//  bool QQmlJSMetaParameter::isList() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK19QQmlJSMetaParameter6isListEv(
    const QQmlJSMetaParameter *self) {
  return self->isList();
}

//  void QQmlJSMetaParameter::setIsList(bool isList)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQmlJSMetaParameter9setIsListEb(
    QQmlJSMetaParameter *self,
    bool isList) {
  self->setIsList(isList);
}

//  bool operator==(const QQmlJSMetaParameter &a, const QQmlJSMetaParameter
//      &b)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK19QQmlJSMetaParameterS1_(
    const QQmlJSMetaParameter *a,
    const QQmlJSMetaParameter *b) {
  return operator==(*a, *b);
}

//  bool operator!=(const QQmlJSMetaParameter &a, const QQmlJSMetaParameter
//      &b)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK19QQmlJSMetaParameterS1_(
    const QQmlJSMetaParameter *a,
    const QQmlJSMetaParameter *b) {
  return operator!=(*a, *b);
}

//  QQmlJSMetaParameter::~QQmlJSMetaParameter()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QQmlJSMetaParameterD1Ev(QQmlJSMetaParameter *self) {
  delete self;
}

//  QList<QQmlJSMetaParameter>::QList()
extern "C" Q_DECL_EXPORT
QList<QQmlJSMetaParameter> *ritual_list_make_QQmlJSMetaParameter() {
  return new QList<QQmlJSMetaParameter>();
}

//  void QList<QQmlJSMetaParameter>::append(const QQmlJSMetaParameter &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QQmlJSMetaParameter(
    QList<QQmlJSMetaParameter> *self,
    const QQmlJSMetaParameter *element) {
  self->append(*element);
}

//  qsizetype QList<QQmlJSMetaParameter>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QQmlJSMetaParameter(
    const QList<QQmlJSMetaParameter> *self) {
  return self->size();
}

//  const QQmlJSMetaParameter &QList<QQmlJSMetaParameter>::at(qsizetype i)
//      const
extern "C" Q_DECL_EXPORT
QQmlJSMetaParameter *ritual_list_at_QQmlJSMetaParameter(
    const QList<QQmlJSMetaParameter> *self,
    long long index) {
  return new QQmlJSMetaParameter(self->at(index));
}

//  QList<QQmlJSMetaParameter>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QQmlJSMetaParameter(QList<QQmlJSMetaParameter> *self) {
  delete self;
}

//  a QSharedPointer<const QQmlJSScope> a ritual of QQmlJSMetaParameter gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QQmlJSMetaParameter__QSharedPointer_const_QQmlJSScope(
    QSharedPointer<const QQmlJSScope> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQmlJSMetaParameter::QQmlJSMetaParameter(const QQmlJSMetaParameter
//      &other)
extern "C" Q_DECL_EXPORT
QQmlJSMetaParameter *ritual_ZN19QQmlJSMetaParameterC1ERKS_(
    const QQmlJSMetaParameter *other) {
  return new QQmlJSMetaParameter(*other);
}

//  reads the data member QString QQmlJSMetaParameter::m_name
extern "C" Q_DECL_EXPORT
QString *ritual_get_19QQmlJSMetaParameter6m_name(QQmlJSMetaParameter *self) {
  return new QString(self->m_name);
}

//  writes the data member QString QQmlJSMetaParameter::m_name
extern "C" Q_DECL_EXPORT
void ritual_set_19QQmlJSMetaParameter6m_name(
    QQmlJSMetaParameter *self,
    const QString *value) {
  self->m_name = *value;
}

//  reads the data member QString QQmlJSMetaParameter::m_typeName
extern "C" Q_DECL_EXPORT
QString *ritual_get_19QQmlJSMetaParameter10m_typeName(
    QQmlJSMetaParameter *self) {
  return new QString(self->m_typeName);
}

//  writes the data member QString QQmlJSMetaParameter::m_typeName
extern "C" Q_DECL_EXPORT
void ritual_set_19QQmlJSMetaParameter10m_typeName(
    QQmlJSMetaParameter *self,
    const QString *value) {
  self->m_typeName = *value;
}

//  reads the data member Constness QQmlJSMetaParameter::m_typeQualifier
extern "C" Q_DECL_EXPORT
QQmlJSMetaParameter::Constness ritual_get_19QQmlJSMetaParameter15m_typeQualifier(
    QQmlJSMetaParameter *self) {
  return self->m_typeQualifier;
}

//  writes the data member Constness QQmlJSMetaParameter::m_typeQualifier
extern "C" Q_DECL_EXPORT
void ritual_set_19QQmlJSMetaParameter15m_typeQualifier(
    QQmlJSMetaParameter *self,
    QQmlJSMetaParameter::Constness value) {
  self->m_typeQualifier = value;
}

//  reads the data member bool QQmlJSMetaParameter::m_isPointer
extern "C" Q_DECL_EXPORT
bool ritual_get_19QQmlJSMetaParameter11m_isPointer(
    QQmlJSMetaParameter *self) {
  return self->m_isPointer;
}

//  writes the data member bool QQmlJSMetaParameter::m_isPointer
extern "C" Q_DECL_EXPORT
void ritual_set_19QQmlJSMetaParameter11m_isPointer(
    QQmlJSMetaParameter *self,
    bool value) {
  self->m_isPointer = value;
}

//  reads the data member bool QQmlJSMetaParameter::m_isList
extern "C" Q_DECL_EXPORT
bool ritual_get_19QQmlJSMetaParameter8m_isList(QQmlJSMetaParameter *self) {
  return self->m_isList;
}

//  writes the data member bool QQmlJSMetaParameter::m_isList
extern "C" Q_DECL_EXPORT
void ritual_set_19QQmlJSMetaParameter8m_isList(
    QQmlJSMetaParameter *self,
    bool value) {
  self->m_isList = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QQmlJSMetaParameter, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QQmlJSMetaParameter() {
  return new QMetaType(QMetaType::fromType<QQmlJSMetaParameter>());
}

//  the QMetaType of QList<QQmlJSMetaParameter>, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QQmlJSMetaParameter() {
  return new QMetaType(QMetaType::fromType<QList<QQmlJSMetaParameter>>());
}

//  the QMetaSequence of QList<QQmlJSMetaParameter>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QQmlJSMetaParameter() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QQmlJSMetaParameter>>());
}
