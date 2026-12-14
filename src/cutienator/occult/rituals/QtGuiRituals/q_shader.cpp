//  Written by hand on 2026-12-14, on his order of that day: the rituals
//  of QShader, a shader as Qt's tool 'qsb' bakes it, in the forms the
//  backends of Qt's rendering layer take. Qt declares it in
//  'rhi/qshader.h' and takes its objects in 'QRhiShaderStage'. The dev
//  tooling writes no ritual file for a class of that folder.
#include <QtGui/rhi/qshader.h>
#include <QtCore/qbytearray.h>

//  QShader::QShader()
extern "C" Q_DECL_EXPORT
QShader *ritual_cute_shader_new() {
  return new QShader();
}

//  QShader::QShader(const QShader &other)
extern "C" Q_DECL_EXPORT
QShader *ritual_cute_shader_copy(const QShader *other) {
  return new QShader(*other);
}

//  QShader::~QShader()
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_drop(QShader *self) {
  delete self;
}

//  void QShader::detach()
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_detach(QShader *self) {
  self->detach();
}

//  bool QShader::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_cute_shader_is_valid(const QShader *self) {
  return self->isValid();
}

//  Stage QShader::stage() const
extern "C" Q_DECL_EXPORT
int ritual_cute_shader_stage(const QShader *self) {
  return static_cast<int>(self->stage());
}

//  void QShader::setStage(Stage stage)
extern "C" Q_DECL_EXPORT
void ritual_cute_shader_set_stage(QShader *self, int stage) {
  self->setStage(static_cast<QShader::Stage>(stage));
}

//  QByteArray QShader::serialized(SerializedFormatVersion version) const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_cute_shader_serialized(const QShader *self, int version) {
  return new QByteArray(self->serialized(
      static_cast<QShader::SerializedFormatVersion>(version)));
}

//  static QShader QShader::fromSerialized(const QByteArray &data)
extern "C" Q_DECL_EXPORT
QShader *ritual_cute_shader_from_serialized(const QByteArray *data) {
  return new QShader(QShader::fromSerialized(*data));
}

//  bool operator==(const QShader &a, const QShader &b)
extern "C" Q_DECL_EXPORT
bool ritual_cute_shader_equal(const QShader *a, const QShader *b) {
  return *a == *b;
}
