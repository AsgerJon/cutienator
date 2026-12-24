//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DRender/qtextureimagedatagenerator.h, Qt 6.12.0. Changes made here are
//  lost, save the Cute++ class CuteQt3DRender_QTextureImageDataGenerator,
//  its constructor ritual and the rituals ritual_cute_generator_*, written by
//  hand on 2026-12-20, and kept by hand; see bin/dev_tooling/by_hand.txt.
#include <Qt3DRender/qtextureimagedatagenerator.h>
#include <atomic>
#include <cstring>
#include <Qt3DRender/Qt3DRender>
#include <Qt3DRender/qtextureimagedata.h>
#include <QtCore/qdebug.h>

//  Of cute_pictures.cpp: how many bytes a picture lacks.
quint64 cutePictureLacks(
    const Qt3DRender::QTextureImageData *given, int layers);

//  A Qt3DRender::QTextureImageDataGenerator that Python can take functions over in. Every Qt3DRender::QTextureImageDataGenerator
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef qintptr (*CuteQt3DRender_QTextureImageDataGeneratorCall0)(
    const void *, int *);
//  Written by hand: the address of the QTextureImageData the Python
//  function gave, which C++ copies, or none.
typedef const Qt3DRender::QTextureImageData *(
    *CuteQt3DRender_QTextureImageDataGeneratorCall1)(const void *, int *);
typedef bool (*CuteQt3DRender_QTextureImageDataGeneratorCall2)(
    const void *, const Qt3DRender::QTextureImageDataGenerator *, int *);
//  Written by hand: the function of Python told as Qt removes a generator
//  Python made, which Qt holds by a shared pointer, or none once Python
//  ends; see ritual_cute_generator_set_gone.
typedef void (*CuteQt3DRender_QTextureImageDataGeneratorGone)(const void *);
static std::atomic<CuteQt3DRender_QTextureImageDataGeneratorGone>
    cuteGeneratorGone{nullptr};

class CuteQt3DRender_QTextureImageDataGenerator
    : public Qt3DRender::QTextureImageDataGenerator {
public:
  using Qt3DRender::QTextureImageDataGenerator::QTextureImageDataGenerator;
  void *taken[3] = {};

  ~CuteQt3DRender_QTextureImageDataGenerator() override {
    CuteQt3DRender_QTextureImageDataGeneratorGone gone =
        cuteGeneratorGone.load();
    if (gone) gone(this);
  }

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK8Qt3DCore16QAbstractFunctor2idEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key,
                     "_ZN10Qt3DRender26QTextureImageDataGeneratorclEv")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(
            key, "_ZNK10Qt3DRender26QTextureImageDataGeneratoreqERKS0_")) {
      taken[2] = call;
      return true;
    }
    return false;
  }

  //  qintptr Qt3DCore::QAbstractFunctor::id() const
  qintptr id() const override {
    if (taken[0]) {
      int handled = 0;
      CuteQt3DRender_QTextureImageDataGeneratorCall0 call =
          reinterpret_cast<CuteQt3DRender_QTextureImageDataGeneratorCall0>(
              taken[0]);
      qintptr given = call(this, &handled);
      if (handled) return given;
    }
    return {};
  }

  //  QTextureImageDataPtr Qt3DRender::QTextureImageDataGenerator::operator()()
  //  Qt declares no copy constructor of QTextureImageData: a new one is
  //  given what Python's holds by its 'operator='. Nothing given back, or
  //  no Python function: a pointer to none, which Qt reads as no data.
  Qt3DRender::QTextureImageDataPtr operator()() override {
    if (taken[1]) {
      int handled = 0;
      CuteQt3DRender_QTextureImageDataGeneratorCall1 call =
          reinterpret_cast<CuteQt3DRender_QTextureImageDataGeneratorCall1>(
              taken[1]);
      const Qt3DRender::QTextureImageData *given = call(this, &handled);
      //  By hand on 2026-12-24 (the ledger's P290): Qt reads as many bytes
      //  as its numbers make. One with fewer is no picture.
      const quint64 lacks = handled && given ? cutePictureLacks(given, 1) : 0;
      if (lacks) {
        qWarning().noquote()
            << "The QTextureImageData a QTextureImageDataGenerator gave has "
               "fewer bytes than its width, height, depth and format make, "
               "and is not used: each row lacks"
            << lacks;
        return {};
      }
      if (handled && given) {
        Qt3DRender::QTextureImageDataPtr made =
            Qt3DRender::QTextureImageDataPtr::create();
        *made = *given;
        return made;
      }
    }
    return {};
  }

  //  bool Qt3DRender::QTextureImageDataGenerator::operator==(const
  //      QTextureImageDataGenerator &other) const
  //  No Python function: the same generator alone is equal.
  bool operator==(
      const Qt3DRender::QTextureImageDataGenerator &other) const override {
    if (taken[2]) {
      int handled = 0;
      CuteQt3DRender_QTextureImageDataGeneratorCall2 call =
          reinterpret_cast<CuteQt3DRender_QTextureImageDataGeneratorCall2>(
              taken[2]);
      bool given = call(this, &other, &handled);
      if (handled) return given;
    }
    return this == &other;
  }
};

//  Qt3DRender::QTextureImageDataGenerator::QTextureImageDataGenerator(),
//      written by hand: one of the Cute++ class, whose abstract methods
//      Python writes
extern "C" Q_DECL_EXPORT
Qt3DRender::QTextureImageDataGenerator *
ritual_ZN10Qt3DRender26QTextureImageDataGeneratorC1Ev() {
  return new CuteQt3DRender_QTextureImageDataGenerator();
}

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

//  Written by hand on 2026-12-20: a generator Python made is shared with Qt by a
//  shared pointer, which removes it as Qt lets go of its last copy. Python
//  holds a weak pointer to it alone, so that what Python keeps never keeps
//  the generator in turn.

//  takes the function of Python told as a generator Python made goes, or
//      nothing as Python ends
extern "C" Q_DECL_EXPORT
void ritual_cute_generator_set_gone(void *gone) {
  cuteGeneratorGone.store(
      reinterpret_cast<CuteQt3DRender_QTextureImageDataGeneratorGone>(gone));
}

//  a weak pointer to the generator a shared pointer shares
extern "C" Q_DECL_EXPORT
QWeakPointer<Qt3DRender::QTextureImageDataGenerator> *
ritual_cute_generator_weak(
    QSharedPointer<Qt3DRender::QTextureImageDataGenerator> *shared) {
  return new QWeakPointer<Qt3DRender::QTextureImageDataGenerator>(*shared);
}

//  a new copy of the shared pointer a weak pointer stands for, or none once
//      Qt has let go of the last copy
extern "C" Q_DECL_EXPORT
QSharedPointer<Qt3DRender::QTextureImageDataGenerator> *
ritual_cute_generator_strong(
    QWeakPointer<Qt3DRender::QTextureImageDataGenerator> *weak) {
  QSharedPointer<Qt3DRender::QTextureImageDataGenerator> strong =
      weak->toStrongRef();
  if (!strong) return nullptr;
  return new QSharedPointer<Qt3DRender::QTextureImageDataGenerator>(strong);
}

//  a weak pointer ritual_cute_generator_weak gave
extern "C" Q_DECL_EXPORT
void ritual_cute_generator_weak_drop(
    QWeakPointer<Qt3DRender::QTextureImageDataGenerator> *weak) {
  delete weak;
}
