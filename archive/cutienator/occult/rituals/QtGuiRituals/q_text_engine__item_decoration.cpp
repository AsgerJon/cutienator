//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qtextengine_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qtextengine_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/qpen.h>

//  QTextEngine::ItemDecoration::ItemDecoration()
extern "C" Q_DECL_EXPORT
QTextEngine::ItemDecoration *ritual_ZN11QTextEngine14ItemDecorationC1Ev() {
  return new QTextEngine::ItemDecoration();
}

//  QTextEngine::ItemDecoration::ItemDecoration(qreal x1, qreal x2, qreal y,
//      const QPen &pen)
extern "C" Q_DECL_EXPORT
QTextEngine::ItemDecoration *ritual_ZN11QTextEngine14ItemDecorationC1EdddRK4QPen(
    qreal x1,
    qreal x2,
    qreal y,
    const QPen *pen) {
  return new QTextEngine::ItemDecoration(x1, x2, y, *pen);
}

//  QTextEngine::ItemDecoration::~ItemDecoration()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QTextEngine14ItemDecorationD1Ev(
    QTextEngine::ItemDecoration *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QTextEngine::ItemDecoration::ItemDecoration(const
//      QTextEngine::ItemDecoration &other)
extern "C" Q_DECL_EXPORT
QTextEngine::ItemDecoration *ritual_ZN11QTextEngine14ItemDecorationC1ERKS0_(
    const QTextEngine::ItemDecoration *other) {
  return new QTextEngine::ItemDecoration(*other);
}

//  reads the data member qreal QTextEngine::ItemDecoration::x1
extern "C" Q_DECL_EXPORT
qreal ritual_get_11QTextEngine14ItemDecoration2x1(
    QTextEngine::ItemDecoration *self) {
  return self->x1;
}

//  writes the data member qreal QTextEngine::ItemDecoration::x1
extern "C" Q_DECL_EXPORT
void ritual_set_11QTextEngine14ItemDecoration2x1(
    QTextEngine::ItemDecoration *self,
    qreal value) {
  self->x1 = value;
}

//  reads the data member qreal QTextEngine::ItemDecoration::x2
extern "C" Q_DECL_EXPORT
qreal ritual_get_11QTextEngine14ItemDecoration2x2(
    QTextEngine::ItemDecoration *self) {
  return self->x2;
}

//  writes the data member qreal QTextEngine::ItemDecoration::x2
extern "C" Q_DECL_EXPORT
void ritual_set_11QTextEngine14ItemDecoration2x2(
    QTextEngine::ItemDecoration *self,
    qreal value) {
  self->x2 = value;
}

//  reads the data member qreal QTextEngine::ItemDecoration::y
extern "C" Q_DECL_EXPORT
qreal ritual_get_11QTextEngine14ItemDecoration1y(
    QTextEngine::ItemDecoration *self) {
  return self->y;
}

//  writes the data member qreal QTextEngine::ItemDecoration::y
extern "C" Q_DECL_EXPORT
void ritual_set_11QTextEngine14ItemDecoration1y(
    QTextEngine::ItemDecoration *self,
    qreal value) {
  self->y = value;
}

//  reads the data member QPen QTextEngine::ItemDecoration::pen
extern "C" Q_DECL_EXPORT
QPen *ritual_get_11QTextEngine14ItemDecoration3pen(
    QTextEngine::ItemDecoration *self) {
  return &self->pen;
}

//  writes the data member QPen QTextEngine::ItemDecoration::pen
extern "C" Q_DECL_EXPORT
void ritual_set_11QTextEngine14ItemDecoration3pen(
    QTextEngine::ItemDecoration *self,
    const QPen *value) {
  self->pen = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QTextEngine::ItemDecoration, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QTextEngine_ItemDecoration() {
  return new QMetaType(QMetaType::fromType<QTextEngine::ItemDecoration>());
}
