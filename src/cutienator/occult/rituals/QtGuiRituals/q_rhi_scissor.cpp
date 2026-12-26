//  Written by hand on 2026-12-14, on his order of that day: the rituals
//  of QRhiScissor, the rectangle outside which a pass draws nothing. Qt
//  declares it in 'rhi/qrhi.h' and takes its objects in
//  'QRhiCommandBuffer::setScissor'. The dev tooling writes no ritual file
//  for a class of that folder.
//  Edited by hand on 2026-12-26 (the ledger's P343): 'ritual_meta_type_'.
#include <QtGui/rhi/qrhi.h>
#include <QtCore/qdebug.h>
#include <QtCore/qmetatype.h>

//  QRhiScissor::QRhiScissor()
extern "C" Q_DECL_EXPORT
QRhiScissor *ritual_cute_rhi_scissor_new() {
  return new QRhiScissor();
}

//  QRhiScissor::QRhiScissor(int x, int y, int w, int h)
extern "C" Q_DECL_EXPORT
QRhiScissor *ritual_cute_rhi_scissor_new_of(int x, int y, int w, int h) {
  return new QRhiScissor(x, y, w, h);
}

//  QRhiScissor::QRhiScissor(const QRhiScissor &other), which the compiler
//      writes
extern "C" Q_DECL_EXPORT
QRhiScissor *ritual_cute_rhi_scissor_copy(const QRhiScissor *other) {
  return new QRhiScissor(*other);
}

//  QRhiScissor::~QRhiScissor(), which the compiler writes
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_scissor_drop(QRhiScissor *self) {
  delete self;
}

//  std::array<int, 4> QRhiScissor::scissor() const
//  The four numbers are left in 'out', which Python made for them.
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_scissor_scissor(const QRhiScissor *self, int *out) {
  const std::array<int, 4> rect = self->scissor();
  for (int i = 0; i < 4; ++i)
    out[i] = rect[i];
}

//  void QRhiScissor::setScissor(int x, int y, int w, int h)
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_scissor_set_scissor(
    QRhiScissor *self,
    int x,
    int y,
    int w,
    int h) {
  self->setScissor(x, y, w, h);
}

//  bool operator==(const QRhiScissor &a, const QRhiScissor &b)
extern "C" Q_DECL_EXPORT
bool ritual_cute_rhi_scissor_equal(
    const QRhiScissor *a,
    const QRhiScissor *b) {
  return *a == *b;
}

//  the QMetaType of QRhiScissor,
//      as QMetaType::fromType gives it, with Qt's operator writing one to
//      a QDebug. By hand on 2026-12-26 (the ledger's P343).
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QRhiScissor() {
  return new QMetaType(QMetaType::fromType<QRhiScissor>());
}

