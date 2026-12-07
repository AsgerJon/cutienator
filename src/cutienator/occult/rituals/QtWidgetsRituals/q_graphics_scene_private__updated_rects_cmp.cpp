//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qgraphicsscene_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/qgraphicsscene_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qrect.h>

//  bool QGraphicsScenePrivate::UpdatedRectsCmp::operator()(const QRectF &a,
//      const QRectF &b) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK21QGraphicsScenePrivate15UpdatedRectsCmpclERK6QRectFS3_(
    const QGraphicsScenePrivate::UpdatedRectsCmp *self,
    const QRectF *a,
    const QRectF *b) {
  return self->operator()(*a, *b);
}

//  QGraphicsScenePrivate::UpdatedRectsCmp::~UpdatedRectsCmp()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QGraphicsScenePrivate15UpdatedRectsCmpD1Ev(
    QGraphicsScenePrivate::UpdatedRectsCmp *self) {
  delete self;
}

#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicsview)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)

//  QGraphicsScenePrivate::UpdatedRectsCmp::UpdatedRectsCmp()
extern "C" Q_DECL_EXPORT
QGraphicsScenePrivate::UpdatedRectsCmp *ritual_ZN21QGraphicsScenePrivate15UpdatedRectsCmpC1Ev() {
  return new QGraphicsScenePrivate::UpdatedRectsCmp();
}

//  QGraphicsScenePrivate::UpdatedRectsCmp::UpdatedRectsCmp(const
//      QGraphicsScenePrivate::UpdatedRectsCmp &other)
extern "C" Q_DECL_EXPORT
QGraphicsScenePrivate::UpdatedRectsCmp *ritual_ZN21QGraphicsScenePrivate15UpdatedRectsCmpC1ERKS0_(
    const QGraphicsScenePrivate::UpdatedRectsCmp *other) {
  return new QGraphicsScenePrivate::UpdatedRectsCmp(*other);
}

#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicsview)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(graphicsview)
#if QT_CONFIG(graphicsview)

//  the QMetaType of QGraphicsScenePrivate::UpdatedRectsCmp, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QGraphicsScenePrivate_UpdatedRectsCmp() {
  return new QMetaType(QMetaType::fromType<QGraphicsScenePrivate::UpdatedRectsCmp>());
}

#endif  // QT_CONFIG(graphicsview)
#endif  // QT_CONFIG(graphicsview)
