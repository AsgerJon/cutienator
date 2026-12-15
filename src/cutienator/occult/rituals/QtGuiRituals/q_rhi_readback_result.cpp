//  Written by hand on 2026-12-15, on his order of 2026-12-14: the rituals of
//  QRhiReadbackResult, what Qt's rendering layer writes into as it reads a
//  texture or a buffer back. Qt declares it in 'rhi/qrhi.h' and takes its
//  objects in 'QRhiResourceUpdateBatch::readBackTexture' and
//  'readBackBuffer'. The dev tooling writes no ritual file for a class of
//  that folder.
#include <QtGui/rhi/qrhi.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qsize.h>

//  Has Qt tell Python as it has written into a result. Qt keeps the address
//  of a result from 'readBackTexture' or 'readBackBuffer' on until it has
//  written there, which may be some frames later, and then calls the data
//  member 'completed'. So every result Python makes has a functor there
//  from the start, around a function of C that Python hands over: 'call'
//  gets the address of the result, lets go of it and runs the function the
//  program set. As the result may be removed inside 'call', nothing is read
//  after it, as in the functor of Qt's own documentation, which deletes its
//  result.
static QRhiReadbackResult *cuteToldResult(
    QRhiReadbackResult *self,
    void (*call)(void *)) {
  self->completed = [self, call]() { call(self); };
  return self;
}

//  QRhiReadbackResult::QRhiReadbackResult(), which the compiler writes. The
//  parentheses make 'format', which Qt gives no value, zero:
//  'QRhiTexture::UnknownFormat'.
extern "C" Q_DECL_EXPORT
QRhiReadbackResult *ritual_cute_rhi_readback_result_new(
    void (*call)(void *)) {
  return cuteToldResult(new QRhiReadbackResult(), call);
}

//  QRhiReadbackResult::QRhiReadbackResult(const QRhiReadbackResult &other),
//      which the compiler writes; 'completed' is that of the new result
extern "C" Q_DECL_EXPORT
QRhiReadbackResult *ritual_cute_rhi_readback_result_copy(
    const QRhiReadbackResult *other,
    void (*call)(void *)) {
  return cuteToldResult(new QRhiReadbackResult(*other), call);
}

//  QRhiReadbackResult::~QRhiReadbackResult(), which the compiler writes
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_readback_result_drop(QRhiReadbackResult *self) {
  delete self;
}

//  reads the data member QRhiTexture::Format QRhiReadbackResult::format
extern "C" Q_DECL_EXPORT
int ritual_cute_rhi_readback_result_format(const QRhiReadbackResult *self) {
  return int(self->format);
}

//  writes the data member QRhiTexture::Format QRhiReadbackResult::format
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_readback_result_set_format(
    QRhiReadbackResult *self,
    int format) {
  self->format = QRhiTexture::Format(format);
}

//  gives where the data member QSize QRhiReadbackResult::pixelSize is
extern "C" Q_DECL_EXPORT
QSize *ritual_cute_rhi_readback_result_pixel_size(QRhiReadbackResult *self) {
  return &self->pixelSize;
}

//  writes the data member QSize QRhiReadbackResult::pixelSize
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_readback_result_set_pixel_size(
    QRhiReadbackResult *self,
    const QSize *pixelSize) {
  self->pixelSize = *pixelSize;
}

//  gives where the data member QByteArray QRhiReadbackResult::data is
extern "C" Q_DECL_EXPORT
QByteArray *ritual_cute_rhi_readback_result_data(QRhiReadbackResult *self) {
  return &self->data;
}

//  writes the data member QByteArray QRhiReadbackResult::data
extern "C" Q_DECL_EXPORT
void ritual_cute_rhi_readback_result_set_data(
    QRhiReadbackResult *self,
    const QByteArray *data) {
  self->data = *data;
}
