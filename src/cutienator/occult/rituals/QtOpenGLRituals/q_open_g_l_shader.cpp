//  Written by dev_tooling.RitualGenerator from the records of
//  QtOpenGL/qopenglshaderprogram.h, Qt 6.12.0. Changes made here are lost.
#include <QtOpenGL/qopenglshaderprogram.h>
#include <QtCore/qstring.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>

//  A QOpenGLShader that Python can take functions over in. Every QOpenGLShader
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQOpenGLShaderCall0)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef bool (*CuteQOpenGLShaderCall1)(const void *, QObject *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQOpenGLShaderCall2)(const void *, QTimerEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQOpenGLShaderCall3)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQOpenGLShaderCall4)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQOpenGLShaderCall5)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQOpenGLShaderCall6)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQOpenGLShader : public QOpenGLShader {
public:
  using QOpenGLShader::QOpenGLShader;
  void *taken[7] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[0] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[1] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[2] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[3] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[4] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[5] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[6] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[0]) {
      int handled = 0;
      CuteQOpenGLShaderCall0 call = reinterpret_cast<CuteQOpenGLShaderCall0>(taken[0]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QObject::event(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  bool QObject::eventFilter(QObject *watched, QEvent *event)
  bool eventFilter(QObject *watched, QEvent *event) override {
    if (taken[1]) {
      int handled = 0;
      CuteQOpenGLShaderCall1 call = reinterpret_cast<CuteQOpenGLShaderCall1>(taken[1]);
      bool given = call(this, watched, event, &handled);
      if (handled) return given;
    }
    return QObject::eventFilter(watched, event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[2]) {
      int handled = 0;
      CuteQOpenGLShaderCall2 call = reinterpret_cast<CuteQOpenGLShaderCall2>(taken[2]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::timerEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[3]) {
      int handled = 0;
      CuteQOpenGLShaderCall3 call = reinterpret_cast<CuteQOpenGLShaderCall3>(taken[3]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[4]) {
      int handled = 0;
      CuteQOpenGLShaderCall4 call = reinterpret_cast<CuteQOpenGLShaderCall4>(taken[4]);
      call(this, event, &handled);
      if (handled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[5]) {
      int handled = 0;
      CuteQOpenGLShaderCall5 call = reinterpret_cast<CuteQOpenGLShaderCall5>(taken[5]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[6]) {
      int handled = 0;
      CuteQOpenGLShaderCall6 call = reinterpret_cast<CuteQOpenGLShaderCall6>(taken[6]);
      call(this, &signal, &handled);
      if (handled) return;
    }
    QObject::disconnectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

  //  The extra method list of the class of Python this object is
  //  of: one for each class, made by ritual_cute_class_meta and
  //  handed over by ritual_cute_set_class_meta, with the function
  //  running its methods (cuteMetaInvoke of cute_slot_object). Qt
  //  asks 'metaObject()' for the list, as of every class moc
  //  wrote.
  const QMetaObject *cuteClassMeta = nullptr;
  int (*cuteMetaInvoke)(QObject *, const QMetaObject *, int,
                        void **) = nullptr;

  const QMetaObject *metaObject() const override {
    return cuteClassMeta ? cuteClassMeta : QOpenGLShader::metaObject();
  }

  //  Takes the extra method list (the index -0x43757465 is 'Cute'
  //  in ASCII) and its function, and hands that function each
  //  call of a method of the list by its number, with the list
  //  the method is in and its place there; every other call goes
  //  to Qt. The lists of the classes of Python a class is built
  //  on come before its own, as moc chains them. A list Python
  //  made has no 'static_metacall', where every one moc wrote has
  //  one: so no 'staticMetaObject' is named, which Qt does not
  //  offer for every class.
  int qt_metacall(QMetaObject::Call cuteKind, int cuteIndex,
                  void **cuteArguments) override {
    if (cuteKind == QMetaObject::CustomCall
        && cuteIndex == -0x43757465) {
      cuteClassMeta =
          static_cast<const QMetaObject *>(cuteArguments[0]);
      cuteMetaInvoke = reinterpret_cast<int (*)(
          QObject *, const QMetaObject *, int, void **)>(
          cuteArguments[1]);
      return 1;
    }
    if (cuteKind == QMetaObject::InvokeMetaMethod
        && cuteClassMeta && cuteMetaInvoke) {
      const QMetaObject *cuteOwner = cuteClassMeta;
      while (cuteOwner && cuteIndex < cuteOwner->methodOffset())
        cuteOwner = cuteOwner->superClass();
      if (cuteOwner && !cuteOwner->d.static_metacall)
        return cuteMetaInvoke(this, cuteOwner,
                              cuteIndex
                              - cuteOwner->methodOffset(),
                              cuteArguments);
    }
    return QOpenGLShader::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QOpenGLShader::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK13QOpenGLShader10metaObjectEv(
    const QOpenGLShader *self) {
  return self->metaObject();
}

//  void *QOpenGLShader::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN13QOpenGLShader11qt_metacastEPKc(
    QOpenGLShader *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QOpenGLShader::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN13QOpenGLShader11qt_metacallEN11QMetaObject4CallEiPPv(
    QOpenGLShader *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QOpenGLShader::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN13QOpenGLShader2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QOpenGLShader::tr(s, c, n));
}

//  QOpenGLShader::QOpenGLShader(QOpenGLShader::ShaderType type, QObject
//      *parent)
extern "C" Q_DECL_EXPORT
QOpenGLShader *ritual_ZN13QOpenGLShaderC1E6QFlagsINS_13ShaderTypeBitEEP7QObject(
    int type,
    QObject *parent) {
  return new CuteQOpenGLShader(
      QFlags<QOpenGLShader::ShaderTypeBit>::fromInt(type),
      parent);
}

//  QOpenGLShader::~QOpenGLShader()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QOpenGLShaderD1Ev(QOpenGLShader *self) {
  delete self;
}

//  QOpenGLShader::ShaderType QOpenGLShader::shaderType() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK13QOpenGLShader10shaderTypeEv(const QOpenGLShader *self) {
  return static_cast<int>(self->shaderType().toInt());
}

//  bool QOpenGLShader::compileSourceCode(const char *source)
extern "C" Q_DECL_EXPORT
bool ritual_ZN13QOpenGLShader17compileSourceCodeEPKc(
    QOpenGLShader *self,
    const char *source) {
  return self->compileSourceCode(source);
}

//  bool QOpenGLShader::compileSourceCode(const QByteArray &source)
extern "C" Q_DECL_EXPORT
bool ritual_ZN13QOpenGLShader17compileSourceCodeERK10QByteArray(
    QOpenGLShader *self,
    const QByteArray *source) {
  return self->compileSourceCode(*source);
}

//  bool QOpenGLShader::compileSourceCode(const QString &source)
extern "C" Q_DECL_EXPORT
bool ritual_ZN13QOpenGLShader17compileSourceCodeERK7QString(
    QOpenGLShader *self,
    const QString *source) {
  return self->compileSourceCode(*source);
}

//  bool QOpenGLShader::compileSourceFile(const QString &fileName)
extern "C" Q_DECL_EXPORT
bool ritual_ZN13QOpenGLShader17compileSourceFileERK7QString(
    QOpenGLShader *self,
    const QString *fileName) {
  return self->compileSourceFile(*fileName);
}

//  QByteArray QOpenGLShader::sourceCode() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK13QOpenGLShader10sourceCodeEv(
    const QOpenGLShader *self) {
  return new QByteArray(self->sourceCode());
}

//  bool QOpenGLShader::isCompiled() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK13QOpenGLShader10isCompiledEv(const QOpenGLShader *self) {
  return self->isCompiled();
}

//  QString QOpenGLShader::log() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK13QOpenGLShader3logEv(const QOpenGLShader *self) {
  return new QString(self->log());
}

//  GLuint QOpenGLShader::shaderId() const
extern "C" Q_DECL_EXPORT
GLuint ritual_ZNK13QOpenGLShader8shaderIdEv(const QOpenGLShader *self) {
  return self->shaderId();
}

//  bool QOpenGLShader::hasOpenGLShaders(ShaderType type, QOpenGLContext
//      *context)
extern "C" Q_DECL_EXPORT
bool ritual_ZN13QOpenGLShader16hasOpenGLShadersE6QFlagsINS_13ShaderTypeBitEEP14QOpenGLContext(
    int type,
    QOpenGLContext *context) {
  return QOpenGLShader::hasOpenGLShaders(
      QFlags<QOpenGLShader::ShaderTypeBit>::fromInt(type),
      context);
}

//  QOpenGLShaderPrivate *QOpenGLShader::d_func()
extern "C" Q_DECL_EXPORT
QOpenGLShaderPrivate *ritual_ZN13QOpenGLShader6d_funcEv(
    QOpenGLShader *self) {
  return self->d_func();
}

//  const QOpenGLShaderPrivate *QOpenGLShader::d_func() const
extern "C" Q_DECL_EXPORT
const QOpenGLShaderPrivate *ritual_ZNK13QOpenGLShader6d_funcEv(
    const QOpenGLShader *self) {
  return self->d_func();
}

//  a Python function taken by a CuteQOpenGLShader, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QOpenGLShader(
    QOpenGLShader *self,
    const char *key,
    void *call) {
  return static_cast<CuteQOpenGLShader *>(self)->take(key, call);
}

//  the method list moc wrote for QOpenGLShader, for the extra method lists
//      of the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QOpenGLShader() {
  return &QOpenGLShader::staticMetaObject;
}

//  QList<QOpenGLShader *>::QList()
extern "C" Q_DECL_EXPORT
QList<QOpenGLShader *> *ritual_list_make_QOpenGLShader_ptr() {
  return new QList<QOpenGLShader *>();
}

//  void QList<QOpenGLShader *>::append(const QOpenGLShader * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QOpenGLShader_ptr(
    QList<QOpenGLShader *> *self,
    QOpenGLShader *element) {
  self->append(element);
}

//  qsizetype QList<QOpenGLShader *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QOpenGLShader_ptr(
    const QList<QOpenGLShader *> *self) {
  return self->size();
}

//  const QOpenGLShader * &QList<QOpenGLShader *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QOpenGLShader *ritual_list_at_QOpenGLShader_ptr(
    const QList<QOpenGLShader *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QOpenGLShader *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QOpenGLShader_ptr(QList<QOpenGLShader *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QList<QOpenGLShader *>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QOpenGLShader_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QOpenGLShader *>>());
}

//  the QMetaSequence of QList<QOpenGLShader *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QOpenGLShader_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QOpenGLShader *>>());
}
