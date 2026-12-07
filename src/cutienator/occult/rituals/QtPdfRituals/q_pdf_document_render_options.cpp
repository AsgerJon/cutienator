//  Written by dev_tooling.RitualGenerator from the records of
//  QtPdf/qpdfdocumentrenderoptions.h, Qt 6.12.0. Changes made here are lost.
#include <QtPdf/qpdfdocumentrenderoptions.h>
#include <QtCore/qrect.h>
#include <QtCore/qsize.h>

//  QPdfDocumentRenderOptions::QPdfDocumentRenderOptions()
extern "C" Q_DECL_EXPORT
QPdfDocumentRenderOptions *ritual_ZN25QPdfDocumentRenderOptionsC1Ev() {
  return new QPdfDocumentRenderOptions();
}

//  Rotation QPdfDocumentRenderOptions::rotation() const
extern "C" Q_DECL_EXPORT
QPdfDocumentRenderOptions::Rotation ritual_ZNK25QPdfDocumentRenderOptions8rotationEv(
    const QPdfDocumentRenderOptions *self) {
  return self->rotation();
}

//  void QPdfDocumentRenderOptions::setRotation(Rotation r)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QPdfDocumentRenderOptions11setRotationENS_8RotationE(
    QPdfDocumentRenderOptions *self,
    QPdfDocumentRenderOptions::Rotation r) {
  self->setRotation(r);
}

//  RenderFlags QPdfDocumentRenderOptions::renderFlags() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK25QPdfDocumentRenderOptions11renderFlagsEv(
    const QPdfDocumentRenderOptions *self) {
  return static_cast<int>(self->renderFlags().toInt());
}

//  void QPdfDocumentRenderOptions::setRenderFlags(RenderFlags r)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QPdfDocumentRenderOptions14setRenderFlagsE6QFlagsINS_10RenderFlagEE(
    QPdfDocumentRenderOptions *self,
    int r) {
  self->setRenderFlags(
      QFlags<QPdfDocumentRenderOptions::RenderFlag>::fromInt(r));
}

//  QRect QPdfDocumentRenderOptions::scaledClipRect() const
extern "C" Q_DECL_EXPORT
QRect *ritual_ZNK25QPdfDocumentRenderOptions14scaledClipRectEv(
    const QPdfDocumentRenderOptions *self) {
  return new QRect(self->scaledClipRect());
}

//  void QPdfDocumentRenderOptions::setScaledClipRect(const QRect &r)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QPdfDocumentRenderOptions17setScaledClipRectERK5QRect(
    QPdfDocumentRenderOptions *self,
    const QRect *r) {
  self->setScaledClipRect(*r);
}

//  QSize QPdfDocumentRenderOptions::scaledSize() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK25QPdfDocumentRenderOptions10scaledSizeEv(
    const QPdfDocumentRenderOptions *self) {
  return new QSize(self->scaledSize());
}

//  void QPdfDocumentRenderOptions::setScaledSize(const QSize &s)
extern "C" Q_DECL_EXPORT
void ritual_ZN25QPdfDocumentRenderOptions13setScaledSizeERK5QSize(
    QPdfDocumentRenderOptions *self,
    const QSize *s) {
  self->setScaledSize(*s);
}

//  bool operator==(const QPdfDocumentRenderOptions &lhs, const
//      QPdfDocumentRenderOptions &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK25QPdfDocumentRenderOptionsS1_(
    const QPdfDocumentRenderOptions *lhs,
    const QPdfDocumentRenderOptions *rhs) {
  return operator==(*lhs, *rhs);
}

//  QPdfDocumentRenderOptions::~QPdfDocumentRenderOptions()
extern "C" Q_DECL_EXPORT
void ritual_ZN25QPdfDocumentRenderOptionsD1Ev(
    QPdfDocumentRenderOptions *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QPdfDocumentRenderOptions::QPdfDocumentRenderOptions(const
//      QPdfDocumentRenderOptions &other)
extern "C" Q_DECL_EXPORT
QPdfDocumentRenderOptions *ritual_ZN25QPdfDocumentRenderOptionsC1ERKS_(
    const QPdfDocumentRenderOptions *other) {
  return new QPdfDocumentRenderOptions(*other);
}

//  reads the data member QRect QPdfDocumentRenderOptions::m_clipRect
extern "C" Q_DECL_EXPORT
QRect *ritual_get_25QPdfDocumentRenderOptions10m_clipRect(
    QPdfDocumentRenderOptions *self) {
  return &self->m_clipRect;
}

//  writes the data member QRect QPdfDocumentRenderOptions::m_clipRect
extern "C" Q_DECL_EXPORT
void ritual_set_25QPdfDocumentRenderOptions10m_clipRect(
    QPdfDocumentRenderOptions *self,
    const QRect *value) {
  self->m_clipRect = *value;
}

//  reads the data member QSize QPdfDocumentRenderOptions::m_scaledSize
extern "C" Q_DECL_EXPORT
QSize *ritual_get_25QPdfDocumentRenderOptions12m_scaledSize(
    QPdfDocumentRenderOptions *self) {
  return &self->m_scaledSize;
}

//  writes the data member QSize QPdfDocumentRenderOptions::m_scaledSize
extern "C" Q_DECL_EXPORT
void ritual_set_25QPdfDocumentRenderOptions12m_scaledSize(
    QPdfDocumentRenderOptions *self,
    const QSize *value) {
  self->m_scaledSize = *value;
}

//  reads the data member quint32 QPdfDocumentRenderOptions::m_renderFlags
extern "C" Q_DECL_EXPORT
quint32 ritual_get_25QPdfDocumentRenderOptions13m_renderFlags(
    QPdfDocumentRenderOptions *self) {
  return self->m_renderFlags;
}

//  writes the data member quint32 QPdfDocumentRenderOptions::m_renderFlags
extern "C" Q_DECL_EXPORT
void ritual_set_25QPdfDocumentRenderOptions13m_renderFlags(
    QPdfDocumentRenderOptions *self,
    quint32 value) {
  self->m_renderFlags = value;
}

//  reads the data member quint32 QPdfDocumentRenderOptions::m_rotation
extern "C" Q_DECL_EXPORT
quint32 ritual_get_25QPdfDocumentRenderOptions10m_rotation(
    QPdfDocumentRenderOptions *self) {
  return self->m_rotation;
}

//  writes the data member quint32 QPdfDocumentRenderOptions::m_rotation
extern "C" Q_DECL_EXPORT
void ritual_set_25QPdfDocumentRenderOptions10m_rotation(
    QPdfDocumentRenderOptions *self,
    quint32 value) {
  self->m_rotation = value;
}

//  reads the data member quint32 QPdfDocumentRenderOptions::m_reserved
extern "C" Q_DECL_EXPORT
quint32 ritual_get_25QPdfDocumentRenderOptions10m_reserved(
    QPdfDocumentRenderOptions *self) {
  return self->m_reserved;
}

//  writes the data member quint32 QPdfDocumentRenderOptions::m_reserved
extern "C" Q_DECL_EXPORT
void ritual_set_25QPdfDocumentRenderOptions10m_reserved(
    QPdfDocumentRenderOptions *self,
    quint32 value) {
  self->m_reserved = value;
}

//  reads the data member quint32 QPdfDocumentRenderOptions::m_reserved2
extern "C" Q_DECL_EXPORT
quint32 ritual_get_25QPdfDocumentRenderOptions11m_reserved2(
    QPdfDocumentRenderOptions *self) {
  return self->m_reserved2;
}

//  writes the data member quint32 QPdfDocumentRenderOptions::m_reserved2
extern "C" Q_DECL_EXPORT
void ritual_set_25QPdfDocumentRenderOptions11m_reserved2(
    QPdfDocumentRenderOptions *self,
    quint32 value) {
  self->m_reserved2 = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QPdfDocumentRenderOptions, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPdfDocumentRenderOptions() {
  return new QMetaType(QMetaType::fromType<QPdfDocumentRenderOptions>());
}
