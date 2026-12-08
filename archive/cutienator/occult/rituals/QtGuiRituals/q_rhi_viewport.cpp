//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/rhi/qrhi.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/rhi/qrhi.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <array>

//  QRhiViewport::QRhiViewport()
extern "C" Q_DECL_EXPORT
QRhiViewport *ritual_ZN12QRhiViewportC1Ev() {
  return new QRhiViewport();
}

//  QRhiViewport::QRhiViewport(float x, float y, float w, float h, float
//      minDepth, float maxDepth)
extern "C" Q_DECL_EXPORT
QRhiViewport *ritual_ZN12QRhiViewportC1Effffff(
    float x,
    float y,
    float w,
    float h,
    float minDepth,
    float maxDepth) {
  return new QRhiViewport(x, y, w, h, minDepth, maxDepth);
}

//  std::array<float, 4> QRhiViewport::viewport() const
extern "C" Q_DECL_EXPORT
std::array<float, 4> *ritual_ZNK12QRhiViewport8viewportEv(
    const QRhiViewport *self) {
  return new std::array<float, 4>(self->viewport());
}

//  void QRhiViewport::setViewport(float x, float y, float w, float h)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QRhiViewport11setViewportEffff(
    QRhiViewport *self,
    float x,
    float y,
    float w,
    float h) {
  self->setViewport(x, y, w, h);
}

//  float QRhiViewport::minDepth() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK12QRhiViewport8minDepthEv(const QRhiViewport *self) {
  return self->minDepth();
}

//  void QRhiViewport::setMinDepth(float minDepth)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QRhiViewport11setMinDepthEf(
    QRhiViewport *self,
    float minDepth) {
  self->setMinDepth(minDepth);
}

//  float QRhiViewport::maxDepth() const
extern "C" Q_DECL_EXPORT
float ritual_ZNK12QRhiViewport8maxDepthEv(const QRhiViewport *self) {
  return self->maxDepth();
}

//  void QRhiViewport::setMaxDepth(float maxDepth)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QRhiViewport11setMaxDepthEf(
    QRhiViewport *self,
    float maxDepth) {
  self->setMaxDepth(maxDepth);
}

//  bool operator==(const QRhiViewport &a, const QRhiViewport &b)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK12QRhiViewportS1_(
    const QRhiViewport *a,
    const QRhiViewport *b) {
  return operator==(*a, *b);
}

//  bool operator!=(const QRhiViewport &a, const QRhiViewport &b)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK12QRhiViewportS1_(
    const QRhiViewport *a,
    const QRhiViewport *b) {
  return operator!=(*a, *b);
}

//  QRhiViewport::~QRhiViewport()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QRhiViewportD1Ev(QRhiViewport *self) {
  delete self;
}

//  a std::array<float, 4> a ritual of QRhiViewport gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QRhiViewport__std_array_float_4(
    std::array<float, 4> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QRhiViewport::QRhiViewport(const QRhiViewport &other)
extern "C" Q_DECL_EXPORT
QRhiViewport *ritual_ZN12QRhiViewportC1ERKS_(const QRhiViewport *other) {
  return new QRhiViewport(*other);
}

//  reads the data member float QRhiViewport::m_minDepth
extern "C" Q_DECL_EXPORT
float ritual_get_12QRhiViewport10m_minDepth(QRhiViewport *self) {
  return self->m_minDepth;
}

//  writes the data member float QRhiViewport::m_minDepth
extern "C" Q_DECL_EXPORT
void ritual_set_12QRhiViewport10m_minDepth(QRhiViewport *self, float value) {
  self->m_minDepth = value;
}

//  reads the data member float QRhiViewport::m_maxDepth
extern "C" Q_DECL_EXPORT
float ritual_get_12QRhiViewport10m_maxDepth(QRhiViewport *self) {
  return self->m_maxDepth;
}

//  writes the data member float QRhiViewport::m_maxDepth
extern "C" Q_DECL_EXPORT
void ritual_set_12QRhiViewport10m_maxDepth(QRhiViewport *self, float value) {
  self->m_maxDepth = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QRhiViewport, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRhiViewport() {
  return new QMetaType(QMetaType::fromType<QRhiViewport>());
}
