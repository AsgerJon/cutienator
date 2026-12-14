//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore5Compat/qxml.h, Qt 6.12.0. Edited by hand on 2026-11-25: added by
//  hand, rituals for functions the generator leaves out: 1. Edited by hand
//  on 2026-12-14 (the ledger's P46): CuteQXmlEntityResolver takes
//  'resolveEntity' over as well, so it leaves no function of the class
//  open, and 'ritual_ZN18QXmlEntityResolverC1Ev' makes one. Kept as it is
//  when the generator runs again.
#include <QtCore5Compat/qxml.h>
#include <QtCore/qstring.h>
#include <cstring>

//  A QXmlEntityResolver that Python can take functions over in. Every QXmlEntityResolver
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef QString * (*CuteQXmlEntityResolverCall0)(const void *, int *);
//  Written by hand on 2026-12-14: C++ hands 'resolveEntity' of Python the
//  two identifiers by their addresses and the address of the pointer the
//  reader takes the input source from, into which the address of the
//  QXmlInputSource Python gives back after its result is written, or
//  nothing for None; see CuteMixin._turnHanded and
//  CuteMixin._writeReferences ('address given back'). The reader removes
//  the input source it was given (qxml.cpp), so Python lets go of it.
typedef bool (*CuteQXmlEntityResolverCall1)(
    const void *, const QString *, const QString *, QXmlInputSource **,
    int *);
class CuteQXmlEntityResolver : public QXmlEntityResolver {
public:
  using QXmlEntityResolver::QXmlEntityResolver;
  void *taken[2] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK18QXmlEntityResolver11errorStringEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(
            key,
            "_ZN18QXmlEntityResolver13resolveEntityERK7QStringS2_RP15"
            "QXmlInputSource")) {
      taken[1] = call;
      return true;
    }
    return false;
  }

  //  bool QXmlEntityResolver::resolveEntity(const QString &publicId, const
  //      QString &systemId, QXmlInputSource *&ret)
  //  Written by hand on 2026-12-14. Without a function of Python, or where
  //  it raised, which Python keeps to raise where it was, the reader is
  //  told to stop, false, and nothing is written into 'ret': Qt has no
  //  function of its own here.
  bool resolveEntity(const QString &publicId, const QString &systemId,
                     QXmlInputSource *&ret) override {
    if (taken[1]) {
      int handled = 0;
      CuteQXmlEntityResolverCall1 call =
          reinterpret_cast<CuteQXmlEntityResolverCall1>(taken[1]);
      bool given = call(this, &publicId, &systemId, &ret, &handled);
      if (handled) return given;
    }
    return false;
  }

  //  QString QXmlEntityResolver::errorString() const
  QString errorString() const override {
    if (taken[0]) {
      int handled = 0;
      CuteQXmlEntityResolverCall0 call = reinterpret_cast<CuteQXmlEntityResolverCall0>(taken[0]);
      QString * given = call(this, &handled);
      if (handled && given) {
        QString back(*given);
        delete given;
        return back;
      }
    }
    return {};
  }
};

//  QXmlEntityResolver::QXmlEntityResolver()
//  Written by hand on 2026-12-14: the constructor C++ writes itself, of
//  the Cute++ class, which leaves no function of the class open now.
extern "C" Q_DECL_EXPORT
QXmlEntityResolver *ritual_ZN18QXmlEntityResolverC1Ev() {
  return new CuteQXmlEntityResolver();
}

//  QXmlEntityResolver::~QXmlEntityResolver()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QXmlEntityResolverD1Ev(QXmlEntityResolver *self) {
  delete self;
}

//  QString QXmlEntityResolver::errorString() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK18QXmlEntityResolver11errorStringEv(
    const QXmlEntityResolver *self) {
  return new QString(self->errorString());
}

//  a Python function taken by a CuteQXmlEntityResolver, for the function
//      named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QXmlEntityResolver(
    QXmlEntityResolver *self,
    const char *key,
    void *call) {
  return static_cast<CuteQXmlEntityResolver *>(self)->take(key, call);
}

//  bool QXmlEntityResolver::resolveEntity(const QString &publicId, const
//      QString &systemId, QXmlInputSource *&ret)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18QXmlEntityResolver13resolveEntityERK7QStringS2_RP15QXmlInputSource(
    QXmlEntityResolver *self,
    const QString *publicId,
    const QString *systemId,
    QXmlInputSource **ret) {
  return self->resolveEntity(*publicId, *systemId, *ret);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QXmlEntityResolver, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QXmlEntityResolver() {
  return new QMetaType(QMetaType::fromType<QXmlEntityResolver>());
}
