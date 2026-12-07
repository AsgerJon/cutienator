//  Written by dev_tooling.RitualGenerator from the records of
//  QtMultimedia/qvideoframe.h, Qt 6.12.0. Changes made here are lost.
#include <QtMultimedia/qvideoframe.h>

//  QVideoFrame::PaintOptions::~PaintOptions()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QVideoFrame12PaintOptionsD1Ev(
    QVideoFrame::PaintOptions *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtGui/qcolor.h>

//  QVideoFrame::PaintOptions::PaintOptions()
extern "C" Q_DECL_EXPORT
QVideoFrame::PaintOptions *ritual_ZN11QVideoFrame12PaintOptionsC1Ev() {
  return new QVideoFrame::PaintOptions();
}

//  QVideoFrame::PaintOptions::PaintOptions(const QVideoFrame::PaintOptions
//      &other)
extern "C" Q_DECL_EXPORT
QVideoFrame::PaintOptions *ritual_ZN11QVideoFrame12PaintOptionsC1ERKS0_(
    const QVideoFrame::PaintOptions *other) {
  return new QVideoFrame::PaintOptions(*other);
}

//  reads the data member QColor QVideoFrame::PaintOptions::backgroundColor
extern "C" Q_DECL_EXPORT
QColor *ritual_get_11QVideoFrame12PaintOptions15backgroundColor(
    QVideoFrame::PaintOptions *self) {
  return &self->backgroundColor;
}

//  writes the data member QColor QVideoFrame::PaintOptions::backgroundColor
extern "C" Q_DECL_EXPORT
void ritual_set_11QVideoFrame12PaintOptions15backgroundColor(
    QVideoFrame::PaintOptions *self,
    const QColor *value) {
  self->backgroundColor = *value;
}

//  reads the data member Qt::AspectRatioMode
//      QVideoFrame::PaintOptions::aspectRatioMode
extern "C" Q_DECL_EXPORT
Qt::AspectRatioMode ritual_get_11QVideoFrame12PaintOptions15aspectRatioMode(
    QVideoFrame::PaintOptions *self) {
  return self->aspectRatioMode;
}

//  writes the data member Qt::AspectRatioMode
//      QVideoFrame::PaintOptions::aspectRatioMode
extern "C" Q_DECL_EXPORT
void ritual_set_11QVideoFrame12PaintOptions15aspectRatioMode(
    QVideoFrame::PaintOptions *self,
    Qt::AspectRatioMode value) {
  self->aspectRatioMode = value;
}

//  reads the data member PaintFlags QVideoFrame::PaintOptions::paintFlags
extern "C" Q_DECL_EXPORT
int ritual_get_11QVideoFrame12PaintOptions10paintFlags(
    QVideoFrame::PaintOptions *self) {
  return static_cast<int>(self->paintFlags.toInt());
}

//  writes the data member PaintFlags QVideoFrame::PaintOptions::paintFlags
extern "C" Q_DECL_EXPORT
void ritual_set_11QVideoFrame12PaintOptions10paintFlags(
    QVideoFrame::PaintOptions *self,
    int value) {
  self->paintFlags = QFlags<QVideoFrame::PaintOptions::PaintFlag>::fromInt(value);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QVideoFrame::PaintOptions, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QVideoFrame_PaintOptions() {
  return new QMetaType(QMetaType::fromType<QVideoFrame::PaintOptions>());
}
