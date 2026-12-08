//  Written by dev_tooling.RitualGenerator from the records of
//  QtMultimedia/6.12.0/QtMultimedia/private/qvideotexturehelper_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtMultimedia/private/qtmultimediaglobal_p.h>
#include <QtMultimedia/QtMultimedia>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtMultimedia/private/qvideotexturehelper_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qsize.h>
#include <QtCore/qstring.h>
#include <QtCore/qpoint.h>
#include <QtGui/qimage.h>

//  bool QVideoTextureHelper::SubtitleLayout::update(const QSize &frameSize,
//      QString text)
extern "C" Q_DECL_EXPORT
bool ritual_ZN19QVideoTextureHelper14SubtitleLayout6updateERK5QSize7QString(
    QVideoTextureHelper::SubtitleLayout *self,
    const QSize *frameSize,
    const QString *text) {
  return self->update(*frameSize, *text);
}

//  void QVideoTextureHelper::SubtitleLayout::draw(QPainter *painter, const
//      QPointF &translate) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK19QVideoTextureHelper14SubtitleLayout4drawEP8QPainterRK7QPointF(
    const QVideoTextureHelper::SubtitleLayout *self,
    QPainter *painter,
    const QPointF *translate) {
  self->draw(painter, *translate);
}

//  QImage QVideoTextureHelper::SubtitleLayout::toImage() const
extern "C" Q_DECL_EXPORT
QImage *ritual_ZNK19QVideoTextureHelper14SubtitleLayout7toImageEv(
    const QVideoTextureHelper::SubtitleLayout *self) {
  return new QImage(self->toImage());
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qrect.h>

//  QVideoTextureHelper::SubtitleLayout::SubtitleLayout()
extern "C" Q_DECL_EXPORT
QVideoTextureHelper::SubtitleLayout *ritual_ZN19QVideoTextureHelper14SubtitleLayoutC1Ev() {
  return new QVideoTextureHelper::SubtitleLayout();
}

//  reads the data member QSize
//      QVideoTextureHelper::SubtitleLayout::videoSize
extern "C" Q_DECL_EXPORT
QSize *ritual_get_19QVideoTextureHelper14SubtitleLayout9videoSize(
    QVideoTextureHelper::SubtitleLayout *self) {
  return &self->videoSize;
}

//  writes the data member QSize
//      QVideoTextureHelper::SubtitleLayout::videoSize
extern "C" Q_DECL_EXPORT
void ritual_set_19QVideoTextureHelper14SubtitleLayout9videoSize(
    QVideoTextureHelper::SubtitleLayout *self,
    const QSize *value) {
  self->videoSize = *value;
}

//  reads the data member QRectF QVideoTextureHelper::SubtitleLayout::bounds
extern "C" Q_DECL_EXPORT
QRectF *ritual_get_19QVideoTextureHelper14SubtitleLayout6bounds(
    QVideoTextureHelper::SubtitleLayout *self) {
  return &self->bounds;
}

//  writes the data member QRectF QVideoTextureHelper::SubtitleLayout::bounds
extern "C" Q_DECL_EXPORT
void ritual_set_19QVideoTextureHelper14SubtitleLayout6bounds(
    QVideoTextureHelper::SubtitleLayout *self,
    const QRectF *value) {
  self->bounds = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QVideoTextureHelper::SubtitleLayout, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QVideoTextureHelper_SubtitleLayout() {
  return new QMetaType(QMetaType::fromType<QVideoTextureHelper::SubtitleLayout>());
}
