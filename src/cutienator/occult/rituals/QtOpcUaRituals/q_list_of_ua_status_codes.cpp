//  Written by hand on 2026-12-07, whole: the rituals of Qt's list
//  'QList<QOpcUa::UaStatusCode>', which 'QList[QOpcUa.UaStatusCode]'
//  gives. Qt declares the enum in its namespace 'QOpcUa' and in no class,
//  so no ritual file of a class holds them: RitualGenerator's ListExpert
//  writes the rituals of a list of an enum into the ritual file of the
//  class declaring the enum. These are its rituals in that shape, for
//  QOpcUaContentFilterElementResult.operandStatusCodes and
//  QOpcUaEventFilterResult.selectClauseResults. Qt declares the enum as
//  'enum UaStatusCode : quint32', so a member crosses as its number, an
//  'unsigned int', which is as wide as quint32 on every system.
#include <QtOpcUa/qopcuatype.h>
#include <QtCore/qlist.h>

//  QList<QOpcUa::UaStatusCode>::QList()
extern "C" Q_DECL_EXPORT
QList<QOpcUa::UaStatusCode> *ritual_cute_ua_status_code_list_make() {
  return new QList<QOpcUa::UaStatusCode>();
}

//  the QMetaType of QList<QOpcUa::UaStatusCode>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_cute_ua_status_code_list_meta_type() {
  return new QMetaType(
      QMetaType::fromType<QList<QOpcUa::UaStatusCode>>());
}

//  the QMetaSequence of QList<QOpcUa::UaStatusCode>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_cute_ua_status_code_list_meta_sequence() {
  return new QMetaSequence(
      QMetaSequence::fromContainer<QList<QOpcUa::UaStatusCode>>());
}

//  void QList<QOpcUa::UaStatusCode>::append(const QOpcUa::UaStatusCode
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_cute_ua_status_code_list_add(
    QList<QOpcUa::UaStatusCode> *self,
    unsigned int element) {
  self->append(static_cast<QOpcUa::UaStatusCode>(element));
}

//  qsizetype QList<QOpcUa::UaStatusCode>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_cute_ua_status_code_list_size(
    const QList<QOpcUa::UaStatusCode> *self) {
  return self->size();
}

//  const QOpcUa::UaStatusCode &QList<QOpcUa::UaStatusCode>::at(qsizetype i)
//      const
extern "C" Q_DECL_EXPORT
unsigned int ritual_cute_ua_status_code_list_at(
    const QList<QOpcUa::UaStatusCode> *self,
    long long index) {
  return static_cast<unsigned int>(self->at(index));
}

//  QList<QOpcUa::UaStatusCode>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_cute_ua_status_code_list_drop(
    QList<QOpcUa::UaStatusCode> *self) {
  delete self;
}
