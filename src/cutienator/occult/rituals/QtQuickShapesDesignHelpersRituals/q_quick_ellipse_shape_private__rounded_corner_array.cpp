//  Written by dev_tooling.RitualGenerator from the records of QtQuickShapesD
//  esignHelpers/6.12.0/QtQuickShapesDesignHelpers/private/qquickellipseshape
//  _p_p.h, Qt 6.12.0. Changes made here are lost.
#include <QtQuickShapesDesignHelpers/6.12.0/QtQuickShapesDesignHelpers/private/qquickshapesdesignhelpersglobal_p.h>
#include <QtQuickShapesDesignHelpers/QtQuickShapesDesignHelpers>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickShapesDesignHelpers/6.12.0/QtQuickShapesDesignHelpers/private/qquickellipseshape_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  RoundedCorner &QQuickEllipseShapePrivate::RoundedCornerArray::operator[](
//      RoundedCornerIndex index)
extern "C" Q_DECL_EXPORT
QQuickEllipseShapePrivate::RoundedCorner *ritual_ZN25QQuickEllipseShapePrivate18RoundedCornerArrayixENS_18RoundedCornerIndexE(
    QQuickEllipseShapePrivate::RoundedCornerArray *self,
    QQuickEllipseShapePrivate::RoundedCornerIndex index) {
  return &(self->operator[](index));
}

//  void QQuickEllipseShapePrivate::RoundedCornerArray::reset()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QQuickEllipseShapePrivate18RoundedCornerArray5resetEv(
    QQuickEllipseShapePrivate::RoundedCornerArray *self) {
  self->reset();
}

//  QQuickEllipseShapePrivate::RoundedCornerArray::~RoundedCornerArray()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QQuickEllipseShapePrivate18RoundedCornerArrayD1Ev(
    QQuickEllipseShapePrivate::RoundedCornerArray *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QQuickEllipseShapePrivate::RoundedCornerArray::RoundedCornerArray()
extern "C" Q_DECL_EXPORT
QQuickEllipseShapePrivate::RoundedCornerArray *ritual_ZN25QQuickEllipseShapePrivate18RoundedCornerArrayC1Ev() {
  return new QQuickEllipseShapePrivate::RoundedCornerArray();
}

//  QQuickEllipseShapePrivate::RoundedCornerArray::RoundedCornerArray(const
//      QQuickEllipseShapePrivate::RoundedCornerArray &other)
extern "C" Q_DECL_EXPORT
QQuickEllipseShapePrivate::RoundedCornerArray *ritual_ZN25QQuickEllipseShapePrivate18RoundedCornerArrayC1ERKS0_(
    const QQuickEllipseShapePrivate::RoundedCornerArray *other) {
  return new QQuickEllipseShapePrivate::RoundedCornerArray(*other);
}
