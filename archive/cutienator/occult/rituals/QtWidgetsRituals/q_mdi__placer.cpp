//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qmdiarea_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(mdiarea)
#if QT_CONFIG(mdiarea)
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/qmdiarea_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qsize.h>
#include <QtCore/qrect.h>
#include <QtCore/qpoint.h>
#include <QtCore/qlist.h>

//  QPoint QMdi::Placer::place(const QSize &size, const QList<QRect> &rects,
//      const QRect &domain) const
extern "C" Q_DECL_EXPORT
QPoint *ritual_ZNK4QMdi6Placer5placeERK5QSizeRK5QListI5QRectERKS5_(
    const QMdi::Placer *self,
    const QSize *size,
    const QList<QRect> *rects,
    const QRect *domain) {
  return new QPoint(self->place(*size, *rects, *domain));
}

//  QMdi::Placer::~Placer()
extern "C" Q_DECL_EXPORT
void ritual_ZN4QMdi6PlacerD1Ev(QMdi::Placer *self) {
  delete self;
}

#endif  // QT_CONFIG(mdiarea)
#endif  // QT_CONFIG(mdiarea)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(mdiarea)
#if QT_CONFIG(mdiarea)

//  the QMetaType of QMdi::Placer, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QMdi_Placer() {
  return new QMetaType(QMetaType::fromType<QMdi::Placer>());
}

#endif  // QT_CONFIG(mdiarea)
#endif  // QT_CONFIG(mdiarea)
