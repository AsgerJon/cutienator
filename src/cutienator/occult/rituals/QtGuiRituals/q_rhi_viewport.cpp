//  Written by hand on 2026-12-14, on his order of that day: the rituals
//  of QRhiViewport, the rectangle of what is drawn into that a pass
//  draws to, with the range of its depth. Qt declares it in 'rhi/qrhi.h'
//  and takes its objects in 'QRhiCommandBuffer::setViewport'. The dev
//  tooling writes no ritual file for a class of that folder.
//  Edited by hand on 2026-12-26 (the ledger's P343): 'ritual_meta_type_'.
#include <QtGui/rhi/qrhi.h>
#include <QtCore/qdebug.h>
#include <QtCore/qmetatype.h>

//  QRhiViewport::QRhiViewport()
extern "C" Q_DECL_EXPORT
QRhiViewport *ritual_cute_rhi_viewport_new() {
  return new QRhiViewport();
}

//  QRhiViewport::QRhiViewport(float x, float y, float w, float h, float
//      minDepth, float maxDepth)
extern "C" Q_DECL_EXPORT
QRhiViewport *ritual_cute_rhi_viewport_new_of(
    double x,
    double y,
    double w,
    double h,
    double minDepth,
    double maxDepth) {
  return new QRhiViewport(
      static_cast<float>(x), static_cast<float>(y), static_cast<float>(w),
      static_cast<float>(h), static_cast<float>(minDepth),
      static_cast<float>(maxDepth));
}

//  QRhiViewport::QRhiViewport(const QRhiViewport &other), which the
//      compiler writes
extern "C" Q_DECL_EXPORT
QRhiViewport *ritual_cute_rhi_viewport_copy(const QRhiViewport *other) {
  return new QRhiViewport(*other);
}

//  QRhiViewport::~QRhiViewport(), which the compiler writes
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_viewport_drop(QRhiViewport *self) {
  delete self;
}

//  std::array<float, 4> QRhiViewport::viewport() const
//  The four numbers are left in 'out', which Python made for them.
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_viewport_viewport(
    const QRhiViewport *self,
    double *out) {
  const std::array<float, 4> rect = self->viewport();
  for (int i = 0; i < 4; ++i)
    out[i] = static_cast<double>(rect[i]);
}

//  void QRhiViewport::setViewport(float x, float y, float w, float h)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_viewport_set_viewport(
    QRhiViewport *self,
    double x,
    double y,
    double w,
    double h) {
  self->setViewport(
      static_cast<float>(x), static_cast<float>(y), static_cast<float>(w),
      static_cast<float>(h));
}

//  float QRhiViewport::minDepth() const
extern "C" Q_DECL_EXPORT
double ritual_cute_rhi_viewport_min_depth(const QRhiViewport *self) {
  return static_cast<double>(self->minDepth());
}

//  void QRhiViewport::setMinDepth(float minDepth)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_viewport_set_min_depth(
    QRhiViewport *self,
    double minDepth) {
  self->setMinDepth(static_cast<float>(minDepth));
}

//  float QRhiViewport::maxDepth() const
extern "C" Q_DECL_EXPORT
double ritual_cute_rhi_viewport_max_depth(const QRhiViewport *self) {
  return static_cast<double>(self->maxDepth());
}

//  void QRhiViewport::setMaxDepth(float maxDepth)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_viewport_set_max_depth(
    QRhiViewport *self,
    double maxDepth) {
  self->setMaxDepth(static_cast<float>(maxDepth));
}

//  bool operator==(const QRhiViewport &a, const QRhiViewport &b)
extern "C" Q_DECL_EXPORT
bool ritual_cute_rhi_viewport_equal(
    const QRhiViewport *a,
    const QRhiViewport *b) {
  return *a == *b;
}

//  the QMetaType of QRhiViewport,
//      as QMetaType::fromType gives it, with Qt's operator writing one to
//      a QDebug. By hand on 2026-12-26 (the ledger's P343).
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRhiViewport() {
  return new QMetaType(QMetaType::fromType<QRhiViewport>());
}

