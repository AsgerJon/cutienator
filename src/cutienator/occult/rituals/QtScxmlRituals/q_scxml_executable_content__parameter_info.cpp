//  Written by dev_tooling.RitualGenerator from the records of
//  QtScxml/qscxmlexecutablecontent.h, Qt 6.12.0. Changes made here are lost.
#include <QtScxml/qscxmlexecutablecontent.h>

//  QScxmlExecutableContent::ParameterInfo::~ParameterInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QScxmlExecutableContent13ParameterInfoD1Ev(
    QScxmlExecutableContent::ParameterInfo *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QScxmlExecutableContent::ParameterInfo::ParameterInfo()
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::ParameterInfo *ritual_ZN23QScxmlExecutableContent13ParameterInfoC1Ev() {
  return new QScxmlExecutableContent::ParameterInfo();
}

//  QScxmlExecutableContent::ParameterInfo::ParameterInfo(const
//      QScxmlExecutableContent::ParameterInfo &other)
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::ParameterInfo *ritual_ZN23QScxmlExecutableContent13ParameterInfoC1ERKS0_(
    const QScxmlExecutableContent::ParameterInfo *other) {
  return new QScxmlExecutableContent::ParameterInfo(*other);
}

//  reads the data member StringId
//      QScxmlExecutableContent::ParameterInfo::name
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::StringId ritual_get_23QScxmlExecutableContent13ParameterInfo4name(
    QScxmlExecutableContent::ParameterInfo *self) {
  return self->name;
}

//  writes the data member StringId
//      QScxmlExecutableContent::ParameterInfo::name
extern "C" Q_DECL_EXPORT
void ritual_set_23QScxmlExecutableContent13ParameterInfo4name(
    QScxmlExecutableContent::ParameterInfo *self,
    QScxmlExecutableContent::StringId value) {
  self->name = value;
}

//  reads the data member EvaluatorId
//      QScxmlExecutableContent::ParameterInfo::expr
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::EvaluatorId ritual_get_23QScxmlExecutableContent13ParameterInfo4expr(
    QScxmlExecutableContent::ParameterInfo *self) {
  return self->expr;
}

//  writes the data member EvaluatorId
//      QScxmlExecutableContent::ParameterInfo::expr
extern "C" Q_DECL_EXPORT
void ritual_set_23QScxmlExecutableContent13ParameterInfo4expr(
    QScxmlExecutableContent::ParameterInfo *self,
    QScxmlExecutableContent::EvaluatorId value) {
  self->expr = value;
}

//  reads the data member StringId
//      QScxmlExecutableContent::ParameterInfo::location
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::StringId ritual_get_23QScxmlExecutableContent13ParameterInfo8location(
    QScxmlExecutableContent::ParameterInfo *self) {
  return self->location;
}

//  writes the data member StringId
//      QScxmlExecutableContent::ParameterInfo::location
extern "C" Q_DECL_EXPORT
void ritual_set_23QScxmlExecutableContent13ParameterInfo8location(
    QScxmlExecutableContent::ParameterInfo *self,
    QScxmlExecutableContent::StringId value) {
  self->location = value;
}

//  QList<QScxmlExecutableContent::ParameterInfo>::QList()
extern "C" Q_DECL_EXPORT
QList<QScxmlExecutableContent::ParameterInfo> *ritual_list_make_QScxmlExecutableContent__ParameterInfo() {
  return new QList<QScxmlExecutableContent::ParameterInfo>();
}

//  void QList<QScxmlExecutableContent::ParameterInfo>::append(const
//      QScxmlExecutableContent::ParameterInfo &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QScxmlExecutableContent__ParameterInfo(
    QList<QScxmlExecutableContent::ParameterInfo> *self,
    const QScxmlExecutableContent::ParameterInfo *element) {
  self->append(*element);
}

//  qsizetype QList<QScxmlExecutableContent::ParameterInfo>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QScxmlExecutableContent__ParameterInfo(
    const QList<QScxmlExecutableContent::ParameterInfo> *self) {
  return self->size();
}

//  const QScxmlExecutableContent::ParameterInfo
//      &QList<QScxmlExecutableContent::ParameterInfo>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::ParameterInfo *ritual_list_at_QScxmlExecutableContent__ParameterInfo(
    const QList<QScxmlExecutableContent::ParameterInfo> *self,
    long long index) {
  return new QScxmlExecutableContent::ParameterInfo(self->at(index));
}

//  QList<QScxmlExecutableContent::ParameterInfo>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QScxmlExecutableContent__ParameterInfo(
    QList<QScxmlExecutableContent::ParameterInfo> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QScxmlExecutableContent::ParameterInfo, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QScxmlExecutableContent_ParameterInfo() {
  return new QMetaType(QMetaType::fromType<QScxmlExecutableContent::ParameterInfo>());
}

//  the QMetaType of QList<QScxmlExecutableContent::ParameterInfo>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QScxmlExecutableContent__ParameterInfo() {
  return new QMetaType(QMetaType::fromType<QList<QScxmlExecutableContent::ParameterInfo>>());
}

//  the QMetaSequence of QList<QScxmlExecutableContent::ParameterInfo>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QScxmlExecutableContent__ParameterInfo() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QScxmlExecutableContent::ParameterInfo>>());
}
