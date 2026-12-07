//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qpaintengine_raster_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qpaintengine_raster_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QClipData::ClipLine::~ClipLine()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QClipData8ClipLineD1Ev(QClipData::ClipLine *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QClipData::ClipLine::ClipLine()
extern "C" Q_DECL_EXPORT
QClipData::ClipLine *ritual_ZN9QClipData8ClipLineC1Ev() {
  return new QClipData::ClipLine();
}

//  QClipData::ClipLine::ClipLine(const QClipData::ClipLine &other)
extern "C" Q_DECL_EXPORT
QClipData::ClipLine *ritual_ZN9QClipData8ClipLineC1ERKS0_(
    const QClipData::ClipLine *other) {
  return new QClipData::ClipLine(*other);
}

//  reads the data member int QClipData::ClipLine::count
extern "C" Q_DECL_EXPORT
int ritual_get_9QClipData8ClipLine5count(QClipData::ClipLine *self) {
  return self->count;
}

//  writes the data member int QClipData::ClipLine::count
extern "C" Q_DECL_EXPORT
void ritual_set_9QClipData8ClipLine5count(
    QClipData::ClipLine *self,
    int value) {
  self->count = value;
}

//  reads the data member QT_FT_Span * QClipData::ClipLine::spans
extern "C" Q_DECL_EXPORT
QT_FT_Span *ritual_get_9QClipData8ClipLine5spans(QClipData::ClipLine *self) {
  return self->spans;
}

//  writes the data member QT_FT_Span * QClipData::ClipLine::spans
extern "C" Q_DECL_EXPORT
void ritual_set_9QClipData8ClipLine5spans(
    QClipData::ClipLine *self,
    QT_FT_Span *value) {
  self->spans = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QClipData::ClipLine, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QClipData_ClipLine() {
  return new QMetaType(QMetaType::fromType<QClipData::ClipLine>());
}
