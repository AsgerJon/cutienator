//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qcolormap.h, Qt 6.12.0. Changes made here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#if QT_REMOVAL_QT7_DEPRECATED_SINCE(6, 11)
#include <QtWidgets/qcolormap.h>
#include <QtGui/qcolor.h>
#include <QtCore/qlist.h>

//  void QColormap::initialize()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QColormap10initializeEv() {
  QColormap::initialize();
}

//  void QColormap::cleanup()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QColormap7cleanupEv() {
  QColormap::cleanup();
}

//  QColormap QColormap::instance(int screen)
extern "C" Q_DECL_EXPORT
QColormap *ritual_ZN9QColormap8instanceEi(int screen) {
  return new QColormap(QColormap::instance(screen));
}

//  QColormap::QColormap(const QColormap &colormap)
extern "C" Q_DECL_EXPORT
QColormap *ritual_ZN9QColormapC1ERKS_(const QColormap *colormap) {
  return new QColormap(*colormap);
}

//  QColormap::~QColormap()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QColormapD1Ev(QColormap *self) {
  delete self;
}

//  QColormap &QColormap::operator=(const QColormap &colormap)
extern "C" Q_DECL_EXPORT
QColormap *ritual_ZN9QColormapaSERKS_(
    QColormap *self,
    const QColormap *colormap) {
  return &(self->operator=(*colormap));
}

//  Mode QColormap::mode() const
extern "C" Q_DECL_EXPORT
QColormap::Mode ritual_ZNK9QColormap4modeEv(const QColormap *self) {
  return self->mode();
}

//  int QColormap::depth() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK9QColormap5depthEv(const QColormap *self) {
  return self->depth();
}

//  int QColormap::size() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK9QColormap4sizeEv(const QColormap *self) {
  return self->size();
}

//  uint QColormap::pixel(const QColor &color) const
extern "C" Q_DECL_EXPORT
uint ritual_ZNK9QColormap5pixelERK6QColor(
    const QColormap *self,
    const QColor *color) {
  return self->pixel(*color);
}

//  const QColor QColormap::colorAt(uint pixel) const
extern "C" Q_DECL_EXPORT
QColor *ritual_ZNK9QColormap7colorAtEj(const QColormap *self, uint pixel) {
  return new QColor(self->colorAt(pixel));
}

//  const QList<QColor> QColormap::colormap() const
extern "C" Q_DECL_EXPORT
QList<QColor> *ritual_ZNK9QColormap8colormapEv(const QColormap *self) {
  return new QList<QColor>(self->colormap());
}

//  QColormap::QColormap()
extern "C" Q_DECL_EXPORT
QColormap *ritual_ZN9QColormapC1Ev() {
  return new QColormap();
}

#endif  // QT_REMOVAL_QT7_DEPRECATED_SINCE(6, 11)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_REMOVAL_QT7_DEPRECATED_SINCE(6, 11)

//  reads the data member QColormapPrivate * QColormap::d
extern "C" Q_DECL_EXPORT
QColormapPrivate *ritual_get_9QColormap1d(QColormap *self) {
  return self->d;
}

//  writes the data member QColormapPrivate * QColormap::d
extern "C" Q_DECL_EXPORT
void ritual_set_9QColormap1d(QColormap *self, QColormapPrivate *value) {
  self->d = value;
}

#endif  // QT_REMOVAL_QT7_DEPRECATED_SINCE(6, 11)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_REMOVAL_QT7_DEPRECATED_SINCE(6, 11)

//  the QMetaType of QColormap, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QColormap() {
  return new QMetaType(QMetaType::fromType<QColormap>());
}

#endif  // QT_REMOVAL_QT7_DEPRECATED_SINCE(6, 11)
