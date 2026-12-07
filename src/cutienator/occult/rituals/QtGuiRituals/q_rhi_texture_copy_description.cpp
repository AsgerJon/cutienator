//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/rhi/qrhi.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/rhi/qrhi.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qsize.h>
#include <QtCore/qpoint.h>

//  QRhiTextureCopyDescription::QRhiTextureCopyDescription()
extern "C" Q_DECL_EXPORT
QRhiTextureCopyDescription *ritual_ZN26QRhiTextureCopyDescriptionC1Ev() {
  return new QRhiTextureCopyDescription();
}

//  QSize QRhiTextureCopyDescription::pixelSize() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK26QRhiTextureCopyDescription9pixelSizeEv(
    const QRhiTextureCopyDescription *self) {
  return new QSize(self->pixelSize());
}

//  void QRhiTextureCopyDescription::setPixelSize(const QSize &sz)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QRhiTextureCopyDescription12setPixelSizeERK5QSize(
    QRhiTextureCopyDescription *self,
    const QSize *sz) {
  self->setPixelSize(*sz);
}

//  int QRhiTextureCopyDescription::sourceLayer() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK26QRhiTextureCopyDescription11sourceLayerEv(
    const QRhiTextureCopyDescription *self) {
  return self->sourceLayer();
}

//  void QRhiTextureCopyDescription::setSourceLayer(int layer)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QRhiTextureCopyDescription14setSourceLayerEi(
    QRhiTextureCopyDescription *self,
    int layer) {
  self->setSourceLayer(layer);
}

//  int QRhiTextureCopyDescription::sourceLevel() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK26QRhiTextureCopyDescription11sourceLevelEv(
    const QRhiTextureCopyDescription *self) {
  return self->sourceLevel();
}

//  void QRhiTextureCopyDescription::setSourceLevel(int level)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QRhiTextureCopyDescription14setSourceLevelEi(
    QRhiTextureCopyDescription *self,
    int level) {
  self->setSourceLevel(level);
}

//  QPoint QRhiTextureCopyDescription::sourceTopLeft() const
extern "C" Q_DECL_EXPORT
QPoint *ritual_ZNK26QRhiTextureCopyDescription13sourceTopLeftEv(
    const QRhiTextureCopyDescription *self) {
  return new QPoint(self->sourceTopLeft());
}

//  void QRhiTextureCopyDescription::setSourceTopLeft(const QPoint &p)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QRhiTextureCopyDescription16setSourceTopLeftERK6QPoint(
    QRhiTextureCopyDescription *self,
    const QPoint *p) {
  self->setSourceTopLeft(*p);
}

//  int QRhiTextureCopyDescription::destinationLayer() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK26QRhiTextureCopyDescription16destinationLayerEv(
    const QRhiTextureCopyDescription *self) {
  return self->destinationLayer();
}

//  void QRhiTextureCopyDescription::setDestinationLayer(int layer)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QRhiTextureCopyDescription19setDestinationLayerEi(
    QRhiTextureCopyDescription *self,
    int layer) {
  self->setDestinationLayer(layer);
}

//  int QRhiTextureCopyDescription::destinationLevel() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK26QRhiTextureCopyDescription16destinationLevelEv(
    const QRhiTextureCopyDescription *self) {
  return self->destinationLevel();
}

//  void QRhiTextureCopyDescription::setDestinationLevel(int level)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QRhiTextureCopyDescription19setDestinationLevelEi(
    QRhiTextureCopyDescription *self,
    int level) {
  self->setDestinationLevel(level);
}

//  QPoint QRhiTextureCopyDescription::destinationTopLeft() const
extern "C" Q_DECL_EXPORT
QPoint *ritual_ZNK26QRhiTextureCopyDescription18destinationTopLeftEv(
    const QRhiTextureCopyDescription *self) {
  return new QPoint(self->destinationTopLeft());
}

//  void QRhiTextureCopyDescription::setDestinationTopLeft(const QPoint &p)
extern "C" Q_DECL_EXPORT
void ritual_ZN26QRhiTextureCopyDescription21setDestinationTopLeftERK6QPoint(
    QRhiTextureCopyDescription *self,
    const QPoint *p) {
  self->setDestinationTopLeft(*p);
}

//  QRhiTextureCopyDescription::~QRhiTextureCopyDescription()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QRhiTextureCopyDescriptionD1Ev(
    QRhiTextureCopyDescription *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QRhiTextureCopyDescription::QRhiTextureCopyDescription(const
//      QRhiTextureCopyDescription &other)
extern "C" Q_DECL_EXPORT
QRhiTextureCopyDescription *ritual_ZN26QRhiTextureCopyDescriptionC1ERKS_(
    const QRhiTextureCopyDescription *other) {
  return new QRhiTextureCopyDescription(*other);
}

//  reads the data member QSize QRhiTextureCopyDescription::m_pixelSize
extern "C" Q_DECL_EXPORT
QSize *ritual_get_26QRhiTextureCopyDescription11m_pixelSize(
    QRhiTextureCopyDescription *self) {
  return &self->m_pixelSize;
}

//  writes the data member QSize QRhiTextureCopyDescription::m_pixelSize
extern "C" Q_DECL_EXPORT
void ritual_set_26QRhiTextureCopyDescription11m_pixelSize(
    QRhiTextureCopyDescription *self,
    const QSize *value) {
  self->m_pixelSize = *value;
}

//  reads the data member int QRhiTextureCopyDescription::m_sourceLayer
extern "C" Q_DECL_EXPORT
int ritual_get_26QRhiTextureCopyDescription13m_sourceLayer(
    QRhiTextureCopyDescription *self) {
  return self->m_sourceLayer;
}

//  writes the data member int QRhiTextureCopyDescription::m_sourceLayer
extern "C" Q_DECL_EXPORT
void ritual_set_26QRhiTextureCopyDescription13m_sourceLayer(
    QRhiTextureCopyDescription *self,
    int value) {
  self->m_sourceLayer = value;
}

//  reads the data member int QRhiTextureCopyDescription::m_sourceLevel
extern "C" Q_DECL_EXPORT
int ritual_get_26QRhiTextureCopyDescription13m_sourceLevel(
    QRhiTextureCopyDescription *self) {
  return self->m_sourceLevel;
}

//  writes the data member int QRhiTextureCopyDescription::m_sourceLevel
extern "C" Q_DECL_EXPORT
void ritual_set_26QRhiTextureCopyDescription13m_sourceLevel(
    QRhiTextureCopyDescription *self,
    int value) {
  self->m_sourceLevel = value;
}

//  reads the data member QPoint QRhiTextureCopyDescription::m_sourceTopLeft
extern "C" Q_DECL_EXPORT
QPoint *ritual_get_26QRhiTextureCopyDescription15m_sourceTopLeft(
    QRhiTextureCopyDescription *self) {
  return &self->m_sourceTopLeft;
}

//  writes the data member QPoint QRhiTextureCopyDescription::m_sourceTopLeft
extern "C" Q_DECL_EXPORT
void ritual_set_26QRhiTextureCopyDescription15m_sourceTopLeft(
    QRhiTextureCopyDescription *self,
    const QPoint *value) {
  self->m_sourceTopLeft = *value;
}

//  reads the data member int QRhiTextureCopyDescription::m_destinationLayer
extern "C" Q_DECL_EXPORT
int ritual_get_26QRhiTextureCopyDescription18m_destinationLayer(
    QRhiTextureCopyDescription *self) {
  return self->m_destinationLayer;
}

//  writes the data member int QRhiTextureCopyDescription::m_destinationLayer
extern "C" Q_DECL_EXPORT
void ritual_set_26QRhiTextureCopyDescription18m_destinationLayer(
    QRhiTextureCopyDescription *self,
    int value) {
  self->m_destinationLayer = value;
}

//  reads the data member int QRhiTextureCopyDescription::m_destinationLevel
extern "C" Q_DECL_EXPORT
int ritual_get_26QRhiTextureCopyDescription18m_destinationLevel(
    QRhiTextureCopyDescription *self) {
  return self->m_destinationLevel;
}

//  writes the data member int QRhiTextureCopyDescription::m_destinationLevel
extern "C" Q_DECL_EXPORT
void ritual_set_26QRhiTextureCopyDescription18m_destinationLevel(
    QRhiTextureCopyDescription *self,
    int value) {
  self->m_destinationLevel = value;
}

//  reads the data member QPoint
//      QRhiTextureCopyDescription::m_destinationTopLeft
extern "C" Q_DECL_EXPORT
QPoint *ritual_get_26QRhiTextureCopyDescription20m_destinationTopLeft(
    QRhiTextureCopyDescription *self) {
  return &self->m_destinationTopLeft;
}

//  writes the data member QPoint
//      QRhiTextureCopyDescription::m_destinationTopLeft
extern "C" Q_DECL_EXPORT
void ritual_set_26QRhiTextureCopyDescription20m_destinationTopLeft(
    QRhiTextureCopyDescription *self,
    const QPoint *value) {
  self->m_destinationTopLeft = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QRhiTextureCopyDescription, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRhiTextureCopyDescription() {
  return new QMetaType(QMetaType::fromType<QRhiTextureCopyDescription>());
}
