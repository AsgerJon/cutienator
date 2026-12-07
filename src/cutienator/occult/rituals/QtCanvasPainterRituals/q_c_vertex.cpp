//  Written by dev_tooling.RitualGenerator from the records of
//  QtCanvasPainter/6.12.0/QtCanvasPainter/private/qcpainterengineutils_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCanvasPainter/QtCanvasPainter>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCanvasPainter/private/qcpainterengineutils_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QCVertex::~QCVertex()
extern "C" Q_DECL_EXPORT
void ritual_ZN8QCVertexD1Ev(QCVertex *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QCVertex::QCVertex()
extern "C" Q_DECL_EXPORT
QCVertex *ritual_ZN8QCVertexC1Ev() {
  return new QCVertex();
}

//  QCVertex::QCVertex(const QCVertex &other)
extern "C" Q_DECL_EXPORT
QCVertex *ritual_ZN8QCVertexC1ERKS_(const QCVertex *other) {
  return new QCVertex(*other);
}

//  reads the data member float QCVertex::x
extern "C" Q_DECL_EXPORT
float ritual_get_8QCVertex1x(QCVertex *self) {
  return self->x;
}

//  writes the data member float QCVertex::x
extern "C" Q_DECL_EXPORT
void ritual_set_8QCVertex1x(QCVertex *self, float value) {
  self->x = value;
}

//  reads the data member float QCVertex::y
extern "C" Q_DECL_EXPORT
float ritual_get_8QCVertex1y(QCVertex *self) {
  return self->y;
}

//  writes the data member float QCVertex::y
extern "C" Q_DECL_EXPORT
void ritual_set_8QCVertex1y(QCVertex *self, float value) {
  self->y = value;
}

//  reads the data member float QCVertex::u
extern "C" Q_DECL_EXPORT
float ritual_get_8QCVertex1u(QCVertex *self) {
  return self->u;
}

//  writes the data member float QCVertex::u
extern "C" Q_DECL_EXPORT
void ritual_set_8QCVertex1u(QCVertex *self, float value) {
  self->u = value;
}

//  reads the data member float QCVertex::v
extern "C" Q_DECL_EXPORT
float ritual_get_8QCVertex1v(QCVertex *self) {
  return self->v;
}

//  writes the data member float QCVertex::v
extern "C" Q_DECL_EXPORT
void ritual_set_8QCVertex1v(QCVertex *self, float value) {
  self->v = value;
}

//  QList<QCVertex>::QList()
extern "C" Q_DECL_EXPORT
QList<QCVertex> *ritual_list_make_QCVertex() {
  return new QList<QCVertex>();
}

//  void QList<QCVertex>::append(const QCVertex &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QCVertex(
    QList<QCVertex> *self,
    const QCVertex *element) {
  self->append(*element);
}

//  qsizetype QList<QCVertex>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QCVertex(const QList<QCVertex> *self) {
  return self->size();
}

//  const QCVertex &QList<QCVertex>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QCVertex *ritual_list_at_QCVertex(
    const QList<QCVertex> *self,
    long long index) {
  return new QCVertex(self->at(index));
}

//  QList<QCVertex>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QCVertex(QList<QCVertex> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QCVertex, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCVertex() {
  return new QMetaType(QMetaType::fromType<QCVertex>());
}

//  the QMetaType of QList<QCVertex>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QCVertex() {
  return new QMetaType(QMetaType::fromType<QList<QCVertex>>());
}

//  the QMetaSequence of QList<QCVertex>, as QMetaSequence::fromContainer
//      gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QCVertex() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QCVertex>>());
}
