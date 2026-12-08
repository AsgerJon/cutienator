//  Written by dev_tooling.RitualGenerator from the records of
//  QtScxml/qscxmlexecutablecontent.h, Qt 6.12.0. Changes made here are lost.
#include <QtScxml/qscxmlexecutablecontent.h>
#include <QtCore/qmetatype.h>

//  QScxmlExecutableContent::InvokeInfo::InvokeInfo()
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::InvokeInfo *ritual_ZN23QScxmlExecutableContent10InvokeInfoC1Ev() {
  return new QScxmlExecutableContent::InvokeInfo();
}

//  QScxmlExecutableContent::InvokeInfo::InvokeInfo(const
//      QScxmlExecutableContent::InvokeInfo &other)
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::InvokeInfo *ritual_ZN23QScxmlExecutableContent10InvokeInfoC1ERKS0_(
    const QScxmlExecutableContent::InvokeInfo *other) {
  return new QScxmlExecutableContent::InvokeInfo(*other);
}

//  QScxmlExecutableContent::InvokeInfo::~InvokeInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QScxmlExecutableContent10InvokeInfoD1Ev(
    QScxmlExecutableContent::InvokeInfo *self) {
  delete self;
}

//  reads the data member StringId QScxmlExecutableContent::InvokeInfo::id
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::StringId ritual_get_23QScxmlExecutableContent10InvokeInfo2id(
    QScxmlExecutableContent::InvokeInfo *self) {
  return self->id;
}

//  writes the data member StringId QScxmlExecutableContent::InvokeInfo::id
extern "C" Q_DECL_EXPORT
void ritual_set_23QScxmlExecutableContent10InvokeInfo2id(
    QScxmlExecutableContent::InvokeInfo *self,
    QScxmlExecutableContent::StringId value) {
  self->id = value;
}

//  reads the data member StringId
//      QScxmlExecutableContent::InvokeInfo::prefix
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::StringId ritual_get_23QScxmlExecutableContent10InvokeInfo6prefix(
    QScxmlExecutableContent::InvokeInfo *self) {
  return self->prefix;
}

//  writes the data member StringId
//      QScxmlExecutableContent::InvokeInfo::prefix
extern "C" Q_DECL_EXPORT
void ritual_set_23QScxmlExecutableContent10InvokeInfo6prefix(
    QScxmlExecutableContent::InvokeInfo *self,
    QScxmlExecutableContent::StringId value) {
  self->prefix = value;
}

//  reads the data member StringId
//      QScxmlExecutableContent::InvokeInfo::location
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::StringId ritual_get_23QScxmlExecutableContent10InvokeInfo8location(
    QScxmlExecutableContent::InvokeInfo *self) {
  return self->location;
}

//  writes the data member StringId
//      QScxmlExecutableContent::InvokeInfo::location
extern "C" Q_DECL_EXPORT
void ritual_set_23QScxmlExecutableContent10InvokeInfo8location(
    QScxmlExecutableContent::InvokeInfo *self,
    QScxmlExecutableContent::StringId value) {
  self->location = value;
}

//  reads the data member StringId
//      QScxmlExecutableContent::InvokeInfo::context
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::StringId ritual_get_23QScxmlExecutableContent10InvokeInfo7context(
    QScxmlExecutableContent::InvokeInfo *self) {
  return self->context;
}

//  writes the data member StringId
//      QScxmlExecutableContent::InvokeInfo::context
extern "C" Q_DECL_EXPORT
void ritual_set_23QScxmlExecutableContent10InvokeInfo7context(
    QScxmlExecutableContent::InvokeInfo *self,
    QScxmlExecutableContent::StringId value) {
  self->context = value;
}

//  reads the data member EvaluatorId
//      QScxmlExecutableContent::InvokeInfo::expr
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::EvaluatorId ritual_get_23QScxmlExecutableContent10InvokeInfo4expr(
    QScxmlExecutableContent::InvokeInfo *self) {
  return self->expr;
}

//  writes the data member EvaluatorId
//      QScxmlExecutableContent::InvokeInfo::expr
extern "C" Q_DECL_EXPORT
void ritual_set_23QScxmlExecutableContent10InvokeInfo4expr(
    QScxmlExecutableContent::InvokeInfo *self,
    QScxmlExecutableContent::EvaluatorId value) {
  self->expr = value;
}

//  reads the data member ContainerId
//      QScxmlExecutableContent::InvokeInfo::finalize
extern "C" Q_DECL_EXPORT
QScxmlExecutableContent::ContainerId ritual_get_23QScxmlExecutableContent10InvokeInfo8finalize(
    QScxmlExecutableContent::InvokeInfo *self) {
  return self->finalize;
}

//  writes the data member ContainerId
//      QScxmlExecutableContent::InvokeInfo::finalize
extern "C" Q_DECL_EXPORT
void ritual_set_23QScxmlExecutableContent10InvokeInfo8finalize(
    QScxmlExecutableContent::InvokeInfo *self,
    QScxmlExecutableContent::ContainerId value) {
  self->finalize = value;
}

//  reads the data member bool
//      QScxmlExecutableContent::InvokeInfo::autoforward
extern "C" Q_DECL_EXPORT
bool ritual_get_23QScxmlExecutableContent10InvokeInfo11autoforward(
    QScxmlExecutableContent::InvokeInfo *self) {
  return self->autoforward;
}

//  writes the data member bool
//      QScxmlExecutableContent::InvokeInfo::autoforward
extern "C" Q_DECL_EXPORT
void ritual_set_23QScxmlExecutableContent10InvokeInfo11autoforward(
    QScxmlExecutableContent::InvokeInfo *self,
    bool value) {
  self->autoforward = value;
}

//  the QMetaType of QScxmlExecutableContent::InvokeInfo, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QScxmlExecutableContent_InvokeInfo() {
  return new QMetaType(QMetaType::fromType<QScxmlExecutableContent::InvokeInfo>());
}
