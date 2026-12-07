//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/6.12.0/QtGui/private/qopenglcontext_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtGui/private/qtguiglobal_p.h>
#if QT_CONFIG(opengl)
#if !defined(QT_NO_OPENGL)
#include <QtGui/private/qtguiglobal_p.h>
#include <QtGui/QtGui>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtGui/private/qopenglcontext_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qlist.h>
#include <cstring>

//  A QOpenGLSharedResource that Python can take functions over in. Every QOpenGLSharedResource
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_OPENGL)
typedef void (*CuteQOpenGLSharedResourceCall0)(const void *, int *);
#endif  // !defined(QT_NO_OPENGL)
#if !defined(QT_NO_OPENGL)
typedef void (*CuteQOpenGLSharedResourceCall1)(const void *, QOpenGLContext *, int *);
#endif  // !defined(QT_NO_OPENGL)
class CuteQOpenGLSharedResource : public QOpenGLSharedResource {
public:
  using QOpenGLSharedResource::QOpenGLSharedResource;
  void *taken[2] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_OPENGL)
    if (!std::strcmp(key, "_ZN21QOpenGLSharedResource18invalidateResourceEv")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_OPENGL)
#if !defined(QT_NO_OPENGL)
    if (!std::strcmp(key, "_ZN21QOpenGLSharedResource12freeResourceEP14QOpenGLContext")) {
      taken[1] = call;
      return true;
    }
#endif  // !defined(QT_NO_OPENGL)
    return false;
  }

#if !defined(QT_NO_OPENGL)
  //  void QOpenGLSharedResource::invalidateResource()
  void invalidateResource() override {
    if (taken[0]) {
      int handled = 0;
      CuteQOpenGLSharedResourceCall0 call = reinterpret_cast<CuteQOpenGLSharedResourceCall0>(taken[0]);
      call(this, &handled);
      if (handled) return;
    }
  }
#endif  // !defined(QT_NO_OPENGL)

#if !defined(QT_NO_OPENGL)
  //  void QOpenGLSharedResource::freeResource(QOpenGLContext *context)
  void freeResource(QOpenGLContext *context) override {
    if (taken[1]) {
      int handled = 0;
      CuteQOpenGLSharedResourceCall1 call = reinterpret_cast<CuteQOpenGLSharedResourceCall1>(taken[1]);
      call(this, context, &handled);
      if (handled) return;
    }
  }
#endif  // !defined(QT_NO_OPENGL)
};

//  QOpenGLSharedResource::QOpenGLSharedResource(QOpenGLContextGroup *group)
extern "C" Q_DECL_EXPORT
QOpenGLSharedResource *ritual_ZN21QOpenGLSharedResourceC1EP19QOpenGLContextGroup(
    QOpenGLContextGroup *group) {
  return new CuteQOpenGLSharedResource(group);
}

//  QOpenGLSharedResource::~QOpenGLSharedResource()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QOpenGLSharedResourceD1Ev(QOpenGLSharedResource *self) {
  delete self;
}

//  QOpenGLContextGroup *QOpenGLSharedResource::group() const
extern "C" Q_DECL_EXPORT
QOpenGLContextGroup *ritual_ZNK21QOpenGLSharedResource5groupEv(
    const QOpenGLSharedResource *self) {
  return self->group();
}

//  void QOpenGLSharedResource::free()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QOpenGLSharedResource4freeEv(QOpenGLSharedResource *self) {
  self->free();
}

//  void QOpenGLSharedResource::invalidateResource()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QOpenGLSharedResource18invalidateResourceEv(
    QOpenGLSharedResource *self) {
  self->invalidateResource();
}

//  void QOpenGLSharedResource::freeResource(QOpenGLContext *context)
extern "C" Q_DECL_EXPORT
void ritual_ZN21QOpenGLSharedResource12freeResourceEP14QOpenGLContext(
    QOpenGLSharedResource *self,
    QOpenGLContext *context) {
  self->freeResource(context);
}

//  a Python function taken by a CuteQOpenGLSharedResource, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QOpenGLSharedResource(
    QOpenGLSharedResource *self,
    const char *key,
    void *call) {
  return static_cast<CuteQOpenGLSharedResource *>(self)->take(key, call);
}

//  QList<QOpenGLSharedResource *>::QList()
extern "C" Q_DECL_EXPORT
QList<QOpenGLSharedResource *> *ritual_list_make_QOpenGLSharedResource_ptr() {
  return new QList<QOpenGLSharedResource *>();
}

//  void QList<QOpenGLSharedResource *>::append(const QOpenGLSharedResource *
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QOpenGLSharedResource_ptr(
    QList<QOpenGLSharedResource *> *self,
    QOpenGLSharedResource *element) {
  self->append(element);
}

//  qsizetype QList<QOpenGLSharedResource *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QOpenGLSharedResource_ptr(
    const QList<QOpenGLSharedResource *> *self) {
  return self->size();
}

//  const QOpenGLSharedResource * &QList<QOpenGLSharedResource
//      *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QOpenGLSharedResource *ritual_list_at_QOpenGLSharedResource_ptr(
    const QList<QOpenGLSharedResource *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QOpenGLSharedResource *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QOpenGLSharedResource_ptr(
    QList<QOpenGLSharedResource *> *self) {
  delete self;
}

#endif  // !defined(QT_NO_OPENGL)
#endif  // QT_CONFIG(opengl)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(opengl)
#if !defined(QT_NO_OPENGL)

//  reads the data member QOpenGLContextGroup *
//      QOpenGLSharedResource::m_group
extern "C" Q_DECL_EXPORT
QOpenGLContextGroup *ritual_get_21QOpenGLSharedResource7m_group(
    QOpenGLSharedResource *self) {
  return self->m_group;
}

//  writes the data member QOpenGLContextGroup *
//      QOpenGLSharedResource::m_group
extern "C" Q_DECL_EXPORT
void ritual_set_21QOpenGLSharedResource7m_group(
    QOpenGLSharedResource *self,
    QOpenGLContextGroup *value) {
  self->m_group = value;
}

#endif  // !defined(QT_NO_OPENGL)
#endif  // QT_CONFIG(opengl)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

#if QT_CONFIG(opengl)
#if !defined(QT_NO_OPENGL)

//  QHash<QOpenGLMultiGroupSharedResource *, QOpenGLSharedResource *>:
//      QHash<QOpenGLMultiGroupSharedResource *, QOpenGLSharedResource *>()
extern "C" Q_DECL_EXPORT
QHash<QOpenGLMultiGroupSharedResource *, QOpenGLSharedResource *> *ritual_map_make_QHash_QOpenGLMultiGroupSharedResource_ptr_QOpenGLSharedResource_ptr() {
  return new QHash<QOpenGLMultiGroupSharedResource *, QOpenGLSharedResource *>();
}

//  QHash<QOpenGLMultiGroupSharedResource *, QOpenGLSharedResource *>:
//      insert(const Key &key, const T &value)
extern "C" Q_DECL_EXPORT
void ritual_map_put_QHash_QOpenGLMultiGroupSharedResource_ptr_QOpenGLSharedResource_ptr(
    QHash<QOpenGLMultiGroupSharedResource *, QOpenGLSharedResource *> *self,
    QOpenGLMultiGroupSharedResource *key,
    QOpenGLSharedResource *value) {
  self->insert(key, value);
}

//  QHash<QOpenGLMultiGroupSharedResource *, QOpenGLSharedResource *>: size()
//      const
extern "C" Q_DECL_EXPORT
long long ritual_map_size_QHash_QOpenGLMultiGroupSharedResource_ptr_QOpenGLSharedResource_ptr(
    const QHash<QOpenGLMultiGroupSharedResource *, QOpenGLSharedResource *> *self) {
  return self->size();
}

//  QHash<QOpenGLMultiGroupSharedResource *, QOpenGLSharedResource *>: the
//      key at a place
extern "C" Q_DECL_EXPORT
QOpenGLMultiGroupSharedResource *ritual_map_key_QHash_QOpenGLMultiGroupSharedResource_ptr_QOpenGLSharedResource_ptr(
    const QHash<QOpenGLMultiGroupSharedResource *, QOpenGLSharedResource *> *self,
    long long index) {
  return *std::next(self->keyBegin(), index);
}

//  QHash<QOpenGLMultiGroupSharedResource *, QOpenGLSharedResource *>: the
//      value at a place
extern "C" Q_DECL_EXPORT
QOpenGLSharedResource *ritual_map_value_QHash_QOpenGLMultiGroupSharedResource_ptr_QOpenGLSharedResource_ptr(
    const QHash<QOpenGLMultiGroupSharedResource *, QOpenGLSharedResource *> *self,
    long long index) {
  return *std::next(self->constBegin(), index);
}

//  QHash<QOpenGLMultiGroupSharedResource *, QOpenGLSharedResource *>:
//      contains(const Key &key) const
extern "C" Q_DECL_EXPORT
bool ritual_map_has_QHash_QOpenGLMultiGroupSharedResource_ptr_QOpenGLSharedResource_ptr(
    const QHash<QOpenGLMultiGroupSharedResource *, QOpenGLSharedResource *> *self,
    QOpenGLMultiGroupSharedResource *key) {
  return self->contains(key);
}

//  QHash<QOpenGLMultiGroupSharedResource *, QOpenGLSharedResource *>:
//      value(const Key &key) const
extern "C" Q_DECL_EXPORT
QOpenGLSharedResource *ritual_map_get_QHash_QOpenGLMultiGroupSharedResource_ptr_QOpenGLSharedResource_ptr(
    const QHash<QOpenGLMultiGroupSharedResource *, QOpenGLSharedResource *> *self,
    QOpenGLMultiGroupSharedResource *key) {
  return self->value(key);
}

//  QHash<QOpenGLMultiGroupSharedResource *, QOpenGLSharedResource *>:
//      ~QHash()
extern "C" Q_DECL_EXPORT
void ritual_map_drop_QHash_QOpenGLMultiGroupSharedResource_ptr_QOpenGLSharedResource_ptr(
    QHash<QOpenGLMultiGroupSharedResource *, QOpenGLSharedResource *> *self) {
  delete self;
}

#endif  // !defined(QT_NO_OPENGL)
#endif  // QT_CONFIG(opengl)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(opengl)
#if !defined(QT_NO_OPENGL)

//  the QMetaType of QOpenGLSharedResource, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QOpenGLSharedResource() {
  return new QMetaType(QMetaType::fromType<QOpenGLSharedResource>());
}

//  the QMetaType of QList<QOpenGLSharedResource *>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QOpenGLSharedResource_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QOpenGLSharedResource *>>());
}

//  the QMetaSequence of QList<QOpenGLSharedResource *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QOpenGLSharedResource_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QOpenGLSharedResource *>>());
}

//  the QMetaType of QHash<QOpenGLMultiGroupSharedResource *,
//      QOpenGLSharedResource *>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_map_meta_type_QHash_QOpenGLMultiGroupSharedResource_ptr_QOpenGLSharedResource_ptr() {
  return new QMetaType(QMetaType::fromType<QHash<QOpenGLMultiGroupSharedResource *, QOpenGLSharedResource *>>());
}

//  the QMetaAssociation of QHash<QOpenGLMultiGroupSharedResource *,
//      QOpenGLSharedResource *>, as QMetaAssociation::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaAssociation *ritual_map_meta_association_QHash_QOpenGLMultiGroupSharedResource_ptr_QOpenGLSharedResource_ptr() {
  return new QMetaAssociation(QMetaAssociation::fromContainer<QHash<QOpenGLMultiGroupSharedResource *, QOpenGLSharedResource *>>());
}

#endif  // !defined(QT_NO_OPENGL)
#endif  // QT_CONFIG(opengl)
