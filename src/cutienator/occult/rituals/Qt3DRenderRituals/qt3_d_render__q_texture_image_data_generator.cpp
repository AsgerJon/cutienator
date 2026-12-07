//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/qtextureimagedatagenerator.h, Qt 6.12.0. Changes made here are
//  lost.
#include <Qt3DRender/qtextureimagedatagenerator.h>
#include <cstring>
#include <Qt3DRender/Qt3DRender>

//  A Qt3DRender::QTextureImageDataGenerator that Python can take functions over in. Every Qt3DRender::QTextureImageDataGenerator
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef qintptr (*CuteQt3DRender_QTextureImageDataGeneratorCall0)(const void *, int *);
class CuteQt3DRender_QTextureImageDataGenerator : public Qt3DRender::QTextureImageDataGenerator {
public:
  using Qt3DRender::QTextureImageDataGenerator::QTextureImageDataGenerator;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK8Qt3DCore16QAbstractFunctor2idEv")) {
      taken[0] = call;
      return true;
    }
    return false;
  }

  //  qintptr Qt3DCore::QAbstractFunctor::id() const
  qintptr id() const override {
    if (taken[0]) {
      int handled = 0;
      CuteQt3DRender_QTextureImageDataGeneratorCall0 call = reinterpret_cast<CuteQt3DRender_QTextureImageDataGeneratorCall0>(taken[0]);
      qintptr given = call(this, &handled);
      if (handled) return given;
    }
    return {};
  }
};

//  Qt3DRender::QTextureImageDataGenerator::~QTextureImageDataGenerator()
extern "C" Q_DECL_EXPORT
void ritual_ZN10Qt3DRender26QTextureImageDataGeneratorD1Ev(
    Qt3DRender::QTextureImageDataGenerator *self) {
  delete self;
}

//  QTextureImageDataPtr Qt3DRender::QTextureImageDataGenerator::operator()()
extern "C" Q_DECL_EXPORT
Qt3DRender::QTextureImageDataPtr *ritual_ZN10Qt3DRender26QTextureImageDataGeneratorclEv(
    Qt3DRender::QTextureImageDataGenerator *self) {
  return new Qt3DRender::QTextureImageDataPtr(self->operator()());
}

//  bool Qt3DRender::QTextureImageDataGenerator::operator==(const
//      QTextureImageDataGenerator &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10Qt3DRender26QTextureImageDataGeneratoreqERKS0_(
    const Qt3DRender::QTextureImageDataGenerator *self,
    const Qt3DRender::QTextureImageDataGenerator *other) {
  return self->operator==(*other);
}

//  a Python function taken by a CuteQt3DRender_QTextureImageDataGenerator,
//      for the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_Qt3DRender_QTextureImageDataGenerator(
    Qt3DRender::QTextureImageDataGenerator *self,
    const char *key,
    void *call) {
  return static_cast<CuteQt3DRender_QTextureImageDataGenerator *>(self)->take(key, call);
}

//  a Qt3DRender::QTextureImageDataPtr a ritual of
//      Qt3DRender::QTextureImageDataGenerator gave
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DRender_QTextureImageDataGenerator__Qt3DRender_QTextureImageDataPtr(
    Qt3DRender::QTextureImageDataPtr *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <Qt3DRender/qtextureimagedata.h>

//  a QSharedPointer<Qt3DRender::QTextureImageData> Python holds (get)
extern "C" Q_DECL_EXPORT
Qt3DRender::QTextureImageData *ritual_get_Qt3DRender_QTextureImageDataGenerator__qsp_Qt3DRender_QTextureImageData(
    QSharedPointer<Qt3DRender::QTextureImageData> *self) {
  return self->get();
}

//  a QSharedPointer<Qt3DRender::QTextureImageData> Python holds (share)
extern "C" Q_DECL_EXPORT
QSharedPointer<Qt3DRender::QTextureImageData> *ritual_share_Qt3DRender_QTextureImageDataGenerator__qsp_Qt3DRender_QTextureImageData(
    Qt3DRender::QTextureImageData *self) {
  return new QSharedPointer<Qt3DRender::QTextureImageData>(self);
}

//  a QSharedPointer<Qt3DRender::QTextureImageData> Python holds (drop)
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DRender_QTextureImageDataGenerator__qsp_Qt3DRender_QTextureImageData(
    QSharedPointer<Qt3DRender::QTextureImageData> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DRender::QTextureImageDataGenerator, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DRender_QTextureImageDataGenerator() {
  return new QMetaType(QMetaType::fromType<Qt3DRender::QTextureImageDataGenerator>());
}
