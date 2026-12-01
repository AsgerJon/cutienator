//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qpdf_p.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#if !defined(QT_NO_PDF)
#include <QtGui/6.12.0/QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/6.12.0/QtGui/private/qpdf_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qpoint.h>

//  QPdfEnginePrivate::DestInfo::DestInfo()
extern "C" Q_DECL_EXPORT
QPdfEnginePrivate::DestInfo *ritual_ZN17QPdfEnginePrivate8DestInfoC1Ev() {
  return new QPdfEnginePrivate::DestInfo();
}

//  reads the data member QString QPdfEnginePrivate::DestInfo::anchor
extern "C" Q_DECL_EXPORT
QString *ritual_get_17QPdfEnginePrivate8DestInfo6anchor(
    QPdfEnginePrivate::DestInfo *self) {
  return new QString(self->anchor);
}

//  writes the data member QString QPdfEnginePrivate::DestInfo::anchor
extern "C" Q_DECL_EXPORT
void ritual_set_17QPdfEnginePrivate8DestInfo6anchor(
    QPdfEnginePrivate::DestInfo *self,
    const QString *value) {
  self->anchor = *value;
}

//  reads the data member uint QPdfEnginePrivate::DestInfo::pageObj
extern "C" Q_DECL_EXPORT
uint ritual_get_17QPdfEnginePrivate8DestInfo7pageObj(
    QPdfEnginePrivate::DestInfo *self) {
  return self->pageObj;
}

//  writes the data member uint QPdfEnginePrivate::DestInfo::pageObj
extern "C" Q_DECL_EXPORT
void ritual_set_17QPdfEnginePrivate8DestInfo7pageObj(
    QPdfEnginePrivate::DestInfo *self,
    uint value) {
  self->pageObj = value;
}

//  reads the data member QPointF QPdfEnginePrivate::DestInfo::coords
extern "C" Q_DECL_EXPORT
QPointF *ritual_get_17QPdfEnginePrivate8DestInfo6coords(
    QPdfEnginePrivate::DestInfo *self) {
  return &self->coords;
}

//  writes the data member QPointF QPdfEnginePrivate::DestInfo::coords
extern "C" Q_DECL_EXPORT
void ritual_set_17QPdfEnginePrivate8DestInfo6coords(
    QPdfEnginePrivate::DestInfo *self,
    const QPointF *value) {
  self->coords = *value;
}

#endif  // !defined(QT_NO_PDF)
