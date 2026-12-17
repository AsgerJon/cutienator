//  Written by dev_tooling.RitualGenerator from the records of
//  QtOpenGL/qopenglversionfunctions.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtCore/qset.h>
#include <iterator>
#include <QtOpenGL/qtopenglglobal.h>
#if !defined(QT_NO_OPENGL)
#include <QtOpenGL/qopenglversionfunctions.h>
#include <cstring>

//  A QAbstractOpenGLFunctions that Python can take functions over in. Every QAbstractOpenGLFunctions
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_OPENGL)
typedef bool (*CuteQAbstractOpenGLFunctionsCall0)(const void *, int *);
#endif  // !defined(QT_NO_OPENGL)
class CuteQAbstractOpenGLFunctions : public QAbstractOpenGLFunctions {
public:
  using QAbstractOpenGLFunctions::QAbstractOpenGLFunctions;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_OPENGL)
    if (!std::strcmp(key, "_ZN24QAbstractOpenGLFunctions25initializeOpenGLFunctionsEv")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_OPENGL)
    return false;
  }

#if !defined(QT_NO_OPENGL)
  //  bool QAbstractOpenGLFunctions::initializeOpenGLFunctions()
  bool initializeOpenGLFunctions() override {
    if (taken[0]) {
      int handled = 0;
      CuteQAbstractOpenGLFunctionsCall0 call = reinterpret_cast<CuteQAbstractOpenGLFunctionsCall0>(taken[0]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QAbstractOpenGLFunctions::initializeOpenGLFunctions();
  }
#endif  // !defined(QT_NO_OPENGL)
};

//  QAbstractOpenGLFunctions::~QAbstractOpenGLFunctions()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QAbstractOpenGLFunctionsD1Ev(
    QAbstractOpenGLFunctions *self) {
  delete self;
}

//  bool QAbstractOpenGLFunctions::initializeOpenGLFunctions()
extern "C" Q_DECL_EXPORT
bool ritual_ZN24QAbstractOpenGLFunctions25initializeOpenGLFunctionsEv(
    QAbstractOpenGLFunctions *self) {
  return self->initializeOpenGLFunctions();
}

//  QAbstractOpenGLFunctionsPrivate *QAbstractOpenGLFunctions::d_func()
extern "C" Q_DECL_EXPORT
QAbstractOpenGLFunctionsPrivate *ritual_ZN24QAbstractOpenGLFunctions6d_funcEv(
    QAbstractOpenGLFunctions *self) {
  return self->d_func();
}

//  const QAbstractOpenGLFunctionsPrivate *QAbstractOpenGLFunctions::d_func()
//      const
extern "C" Q_DECL_EXPORT
const QAbstractOpenGLFunctionsPrivate *ritual_ZNK24QAbstractOpenGLFunctions6d_funcEv(
    const QAbstractOpenGLFunctions *self) {
  return self->d_func();
}

//  QAbstractOpenGLFunctions::QAbstractOpenGLFunctions()
extern "C" Q_DECL_EXPORT
QAbstractOpenGLFunctions *ritual_ZN24QAbstractOpenGLFunctionsC1Ev() {
  return new CuteQAbstractOpenGLFunctions();
}

//  bool QAbstractOpenGLFunctions::isInitialized() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK24QAbstractOpenGLFunctions13isInitializedEv(
    const QAbstractOpenGLFunctions *self) {
  return self->isInitialized();
}

//  void QAbstractOpenGLFunctions::setOwningContext(const QOpenGLContext
//      *context)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QAbstractOpenGLFunctions16setOwningContextEPK14QOpenGLContext(
    QAbstractOpenGLFunctions *self,
    const QOpenGLContext *context) {
  self->setOwningContext(context);
}

//  QOpenGLContext *QAbstractOpenGLFunctions::owningContext() const
extern "C" Q_DECL_EXPORT
QOpenGLContext *ritual_ZNK24QAbstractOpenGLFunctions13owningContextEv(
    const QAbstractOpenGLFunctions *self) {
  return self->owningContext();
}

//  a Python function taken by a CuteQAbstractOpenGLFunctions, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QAbstractOpenGLFunctions(
    QAbstractOpenGLFunctions *self,
    const char *key,
    void *call) {
  return static_cast<CuteQAbstractOpenGLFunctions *>(self)->take(key, call);
}

//  bool QAbstractOpenGLFunctions::initializeOpenGLFunctions()
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN24QAbstractOpenGLFunctions25initializeOpenGLFunctionsEv(
    QAbstractOpenGLFunctions *self) {
  return self->QAbstractOpenGLFunctions::initializeOpenGLFunctions();
}

#endif  // !defined(QT_NO_OPENGL)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !defined(QT_NO_OPENGL)

//  reads the data member QAbstractOpenGLFunctionsPrivate *
//      QAbstractOpenGLFunctions::d_ptr
extern "C" Q_DECL_EXPORT
QAbstractOpenGLFunctionsPrivate *ritual_get_24QAbstractOpenGLFunctions5d_ptr(
    QAbstractOpenGLFunctions *self) {
  return self->d_ptr;
}

//  writes the data member QAbstractOpenGLFunctionsPrivate *
//      QAbstractOpenGLFunctions::d_ptr
extern "C" Q_DECL_EXPORT
void ritual_set_24QAbstractOpenGLFunctions5d_ptr(
    QAbstractOpenGLFunctions *self,
    QAbstractOpenGLFunctionsPrivate *value) {
  self->d_ptr = value;
}

#endif  // !defined(QT_NO_OPENGL)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if !defined(QT_NO_OPENGL)

//  QSet<QAbstractOpenGLFunctions *>::QSet()
extern "C" Q_DECL_EXPORT
QSet<QAbstractOpenGLFunctions *> *ritual_qset_make_QAbstractOpenGLFunctions_ptr() {
  return new QSet<QAbstractOpenGLFunctions *>();
}

//  void QSet<QAbstractOpenGLFunctions *>::insert(const
//      QAbstractOpenGLFunctions * &value)
extern "C" Q_DECL_EXPORT
void ritual_qset_add_QAbstractOpenGLFunctions_ptr(
    QSet<QAbstractOpenGLFunctions *> *self,
    QAbstractOpenGLFunctions *element) {
  self->insert(element);
}

//  qsizetype QSet<QAbstractOpenGLFunctions *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_qset_size_QAbstractOpenGLFunctions_ptr(
    const QSet<QAbstractOpenGLFunctions *> *self) {
  return self->size();
}

//  const QAbstractOpenGLFunctions * &QSet<QAbstractOpenGLFunctions
//      *>::const_iterator::operator*() const
extern "C" Q_DECL_EXPORT
QAbstractOpenGLFunctions *ritual_qset_at_QAbstractOpenGLFunctions_ptr(
    const QSet<QAbstractOpenGLFunctions *> *self,
    long long index) {
  return *std::next(self->cbegin(), index);
}

//  QSet<QAbstractOpenGLFunctions *>::~QSet()
extern "C" Q_DECL_EXPORT
void ritual_qset_drop_QAbstractOpenGLFunctions_ptr(
    QSet<QAbstractOpenGLFunctions *> *self) {
  delete self;
}

#endif  // !defined(QT_NO_OPENGL)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmap.h>
#include <QtCore/qhash.h>

#if !defined(QT_NO_OPENGL)

//  QHash<QOpenGLVersionProfile, QAbstractOpenGLFunctions *>:
//      QHash<QOpenGLVersionProfile, QAbstractOpenGLFunctions *>()
extern "C" Q_DECL_EXPORT
QHash<QOpenGLVersionProfile, QAbstractOpenGLFunctions *> *ritual_map_make_QHash_QOpenGLVersionProfile_QAbstractOpenGLFunctions_ptr() {
  return new QHash<QOpenGLVersionProfile, QAbstractOpenGLFunctions *>();
}

//  QHash<QOpenGLVersionProfile, QAbstractOpenGLFunctions *>: insert(const
//      Key &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QHash_QOpenGLVersionProfile_QAbstractOpenGLFunctions_ptr(
    QHash<QOpenGLVersionProfile, QAbstractOpenGLFunctions *> *self,
    const QOpenGLVersionProfile *key,
    QAbstractOpenGLFunctions *value) {
  self->insert(*key, value);
}

//  QHash<QOpenGLVersionProfile, QAbstractOpenGLFunctions *>: size() const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QHash_QOpenGLVersionProfile_QAbstractOpenGLFunctions_ptr(
    const QHash<QOpenGLVersionProfile, QAbstractOpenGLFunctions *> *self) {
  return self->size();
}

//  QHash<QOpenGLVersionProfile, QAbstractOpenGLFunctions *>: the key at a
//      place
extern "C" Q_DECL_EXPORT
QOpenGLVersionProfile *ritual_map_key_QHash_QOpenGLVersionProfile_QAbstractOpenGLFunctions_ptr(
    const QHash<QOpenGLVersionProfile, QAbstractOpenGLFunctions *> *self,
    long long index) {
  return new QOpenGLVersionProfile(*std::next(self->keyBegin(), index));
}

//  QHash<QOpenGLVersionProfile, QAbstractOpenGLFunctions *>: the value at a
//      place
extern "C" Q_DECL_EXPORT
QAbstractOpenGLFunctions *ritual_map_value_QHash_QOpenGLVersionProfile_QAbstractOpenGLFunctions_ptr(
    const QHash<QOpenGLVersionProfile, QAbstractOpenGLFunctions *> *self,
    long long index) {
  return *std::next(self->constBegin(), index);
}

//  QHash<QOpenGLVersionProfile, QAbstractOpenGLFunctions *>: contains(const
//      Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QHash_QOpenGLVersionProfile_QAbstractOpenGLFunctions_ptr(
    const QHash<QOpenGLVersionProfile, QAbstractOpenGLFunctions *> *self,
    const QOpenGLVersionProfile *key) {
  return self->contains(*key);
}

//  QHash<QOpenGLVersionProfile, QAbstractOpenGLFunctions *>: value(const Key
//      &key) const
extern "C" Q_DECL_EXPORT
QAbstractOpenGLFunctions *ritual_map_get_QHash_QOpenGLVersionProfile_QAbstractOpenGLFunctions_ptr(
    const QHash<QOpenGLVersionProfile, QAbstractOpenGLFunctions *> *self,
    const QOpenGLVersionProfile *key) {
  return self->value(*key);
}

//  QHash<QOpenGLVersionProfile, QAbstractOpenGLFunctions *>: ~QHash()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QHash_QOpenGLVersionProfile_QAbstractOpenGLFunctions_ptr(
    QHash<QOpenGLVersionProfile, QAbstractOpenGLFunctions *> *self) {
  delete self;
}

#endif  // !defined(QT_NO_OPENGL)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !defined(QT_NO_OPENGL)

//  the QMetaType of QAbstractOpenGLFunctions, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAbstractOpenGLFunctions() {
  return new QMetaType(QMetaType::fromType<QAbstractOpenGLFunctions>());
}

//  the QMetaType of QSet<QAbstractOpenGLFunctions *>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_qset_meta_type_QAbstractOpenGLFunctions_ptr() {
  return new QMetaType(QMetaType::fromType<QSet<QAbstractOpenGLFunctions *>>());
}

//  the QMetaSequence of QSet<QAbstractOpenGLFunctions *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_qset_meta_sequence_QAbstractOpenGLFunctions_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QSet<QAbstractOpenGLFunctions *>>());
}

//  the QMetaAssociation of QSet<QAbstractOpenGLFunctions *>, as
//      QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *
ritual_qset_meta_association_QAbstractOpenGLFunctions_ptr() {
  return new QMetaAssociation(
      QMetaAssociation::fromContainer<QSet<QAbstractOpenGLFunctions *>>());
}

//  the QMetaType of QHash<QOpenGLVersionProfile, QAbstractOpenGLFunctions
//      *>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QHash_QOpenGLVersionProfile_QAbstractOpenGLFunctions_ptr() {
  return new QMetaType(QMetaType::fromType<QHash<QOpenGLVersionProfile, QAbstractOpenGLFunctions *>>());
}

//  the QMetaAssociation of QHash<QOpenGLVersionProfile,
//      QAbstractOpenGLFunctions *>, as QMetaAssociation::fromContainer gives
//      it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QHash_QOpenGLVersionProfile_QAbstractOpenGLFunctions_ptr() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QHash<QOpenGLVersionProfile, QAbstractOpenGLFunctions *>>());
}

#endif  // !defined(QT_NO_OPENGL)
