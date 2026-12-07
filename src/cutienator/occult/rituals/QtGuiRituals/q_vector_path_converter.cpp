//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qpainterpath_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qpainterpath_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QVectorPathConverter::QVectorPathConverter(const
//      QList<QPainterPath::Element> &path, bool hasWindingFill, bool convex)
extern "C" Q_DECL_EXPORT
QVectorPathConverter *ritual_ZN20QVectorPathConverterC1ERK5QListIN12QPainterPath7ElementEEbb(
    const QList<QPainterPath::Element> *path,
    bool hasWindingFill,
    bool convex) {
  return new QVectorPathConverter(*path, hasWindingFill, convex);
}

//  const QVectorPath &QVectorPathConverter::vectorPath()
extern "C" Q_DECL_EXPORT
const QVectorPath *ritual_ZN20QVectorPathConverter10vectorPathEv(
    QVectorPathConverter *self) {
  return &(self->vectorPath());
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QVectorPathData QVectorPathConverter::pathData
extern "C" Q_DECL_EXPORT
QVectorPathConverter::QVectorPathData *ritual_get_20QVectorPathConverter8pathData(
    QVectorPathConverter *self) {
  return &self->pathData;
}

//  writes the data member QVectorPathData QVectorPathConverter::pathData
extern "C" Q_DECL_EXPORT
void ritual_set_20QVectorPathConverter8pathData(
    QVectorPathConverter *self,
    const QVectorPathConverter::QVectorPathData *value) {
  self->pathData = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QVectorPathConverter, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QVectorPathConverter() {
  return new QMetaType(QMetaType::fromType<QVectorPathConverter>());
}
