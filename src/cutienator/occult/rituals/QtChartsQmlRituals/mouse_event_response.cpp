//  Written by dev_tooling.RitualGenerator from the records of
//  QtChartsQml/6.12.0/QtChartsQml/private/declarativeabstractrendernode_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtChartsQml/private/declarativechartglobal_p.h>
#include <QtChartsQml/QtChartsQml>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtChartsQml/private/declarativeabstractrendernode_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qpoint.h>

//  MouseEventResponse::MouseEventResponse()
extern "C" Q_DECL_EXPORT
MouseEventResponse *ritual_ZN18MouseEventResponseC1Ev() {
  return new MouseEventResponse();
}

//  MouseEventResponse::MouseEventResponse(MouseEventType t, const QPoint &p,
//      const QXYSeries *s)
extern "C" Q_DECL_EXPORT
MouseEventResponse *ritual_ZN18MouseEventResponseC1ENS_14MouseEventTypeERK6QPointPK9QXYSeries(
    MouseEventResponse::MouseEventType t,
    const QPoint *p,
    const QXYSeries *s) {
  return new MouseEventResponse(t, *p, s);
}

//  MouseEventResponse::~MouseEventResponse()
extern "C" Q_DECL_EXPORT
void ritual_ZN18MouseEventResponseD1Ev(MouseEventResponse *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  MouseEventResponse::MouseEventResponse(const MouseEventResponse &other)
extern "C" Q_DECL_EXPORT
MouseEventResponse *ritual_ZN18MouseEventResponseC1ERKS_(
    const MouseEventResponse *other) {
  return new MouseEventResponse(*other);
}

//  reads the data member MouseEventType MouseEventResponse::type
extern "C" Q_DECL_EXPORT
MouseEventResponse::MouseEventType ritual_get_18MouseEventResponse4type(
    MouseEventResponse *self) {
  return self->type;
}

//  writes the data member MouseEventType MouseEventResponse::type
extern "C" Q_DECL_EXPORT
void ritual_set_18MouseEventResponse4type(
    MouseEventResponse *self,
    MouseEventResponse::MouseEventType value) {
  self->type = value;
}

//  reads the data member QPoint MouseEventResponse::point
extern "C" Q_DECL_EXPORT
QPoint *ritual_get_18MouseEventResponse5point(MouseEventResponse *self) {
  return &self->point;
}

//  writes the data member QPoint MouseEventResponse::point
extern "C" Q_DECL_EXPORT
void ritual_set_18MouseEventResponse5point(
    MouseEventResponse *self,
    const QPoint *value) {
  self->point = *value;
}

//  reads the data member const QXYSeries * MouseEventResponse::series
extern "C" Q_DECL_EXPORT
const QXYSeries *ritual_get_18MouseEventResponse6series(
    MouseEventResponse *self) {
  return self->series;
}

//  writes the data member const QXYSeries * MouseEventResponse::series
extern "C" Q_DECL_EXPORT
void ritual_set_18MouseEventResponse6series(
    MouseEventResponse *self,
    const QXYSeries *value) {
  self->series = value;
}

//  QList<MouseEventResponse>::QList()
extern "C" Q_DECL_EXPORT
QList<MouseEventResponse> *ritual_list_make_MouseEventResponse() {
  return new QList<MouseEventResponse>();
}

//  void QList<MouseEventResponse>::append(const MouseEventResponse &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_MouseEventResponse(
    QList<MouseEventResponse> *self,
    const MouseEventResponse *element) {
  self->append(*element);
}

//  qsizetype QList<MouseEventResponse>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_MouseEventResponse(
    const QList<MouseEventResponse> *self) {
  return self->size();
}

//  const MouseEventResponse &QList<MouseEventResponse>::at(qsizetype i)
//      const
extern "C" Q_DECL_EXPORT
MouseEventResponse *ritual_list_at_MouseEventResponse(
    const QList<MouseEventResponse> *self,
    long long index) {
  return new MouseEventResponse(self->at(index));
}

//  QList<MouseEventResponse>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_MouseEventResponse(QList<MouseEventResponse> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of MouseEventResponse, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_MouseEventResponse() {
  return new QMetaType(QMetaType::fromType<MouseEventResponse>());
}

//  the QMetaType of QList<MouseEventResponse>, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_MouseEventResponse() {
  return new QMetaType(QMetaType::fromType<QList<MouseEventResponse>>());
}

//  the QMetaSequence of QList<MouseEventResponse>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_MouseEventResponse() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<MouseEventResponse>>());
}
