//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qlocale_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qlocale_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qvariant.h>
#include <QtCore/qlocale.h>
#include <cstring>
#include <QtCore/QSharedDataPointer>
#include <QtCore/QLocale>

//  A QSystemLocale that Python can take functions over in. Every QSystemLocale
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef const QLocale * (*CuteQSystemLocaleCall0)(const void *, int *);
class CuteQSystemLocale : public QSystemLocale {
public:
  using QSystemLocale::QSystemLocale;
  void *taken[1] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK13QSystemLocale14fallbackLocaleEv")) {
      taken[0] = call;
      return true;
    }
    return false;
  }

  //  QLocale QSystemLocale::fallbackLocale() const
  QLocale fallbackLocale() const override {
    if (taken[0]) {
      int handled = 0;
      CuteQSystemLocaleCall0 call = reinterpret_cast<CuteQSystemLocaleCall0>(taken[0]);
      const QLocale * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QSystemLocale::fallbackLocale();
  }
};

//  QSystemLocale::QSystemLocale()
extern "C" Q_DECL_EXPORT
QSystemLocale *ritual_ZN13QSystemLocaleC1Ev() {
  return new CuteQSystemLocale();
}

//  QSystemLocale::~QSystemLocale()
extern "C" Q_DECL_EXPORT
void ritual_ZN13QSystemLocaleD1Ev(QSystemLocale *self) {
  delete self;
}

//  QVariant QSystemLocale::query(QueryType type, QVariant &&in) const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK13QSystemLocale5queryENS_9QueryTypeEO8QVariant(
    const QSystemLocale *self,
    QSystemLocale::QueryType type,
    QVariant *in) {
  return new QVariant(self->query(type, std::move(*in)));
}

//  QLocale QSystemLocale::fallbackLocale() const
extern "C" Q_DECL_EXPORT
QLocale *ritual_ZNK13QSystemLocale14fallbackLocaleEv(
    const QSystemLocale *self) {
  return new QLocale(self->fallbackLocale());
}

//  qsizetype QSystemLocale::fallbackLocaleIndex() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK13QSystemLocale19fallbackLocaleIndexEv(
    const QSystemLocale *self) {
  return self->fallbackLocaleIndex();
}

//  const QSharedDataPointer<QLocalePrivate> QSystemLocale::localeData(const
//      QLocale &locale) const
extern "C" Q_DECL_EXPORT
QSharedDataPointer<QLocalePrivate> *ritual_ZNK13QSystemLocale10localeDataERK7QLocale(
    const QSystemLocale *self,
    const QLocale *locale) {
  return new QSharedDataPointer<QLocalePrivate>(self->localeData(*locale));
}

//  a Python function taken by a CuteQSystemLocale, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QSystemLocale(
    QSystemLocale *self,
    const char *key,
    void *call) {
  return static_cast<CuteQSystemLocale *>(self)->take(key, call);
}

//  QLocale QSystemLocale::fallbackLocale() const
extern "C" Q_DECL_EXPORT
QLocale *ritual_own_ZNK13QSystemLocale14fallbackLocaleEv(
    const QSystemLocale *self) {
  return new QLocale(self->QSystemLocale::fallbackLocale());
}

//  a QSharedDataPointer<QLocalePrivate> a ritual of QSystemLocale gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QSystemLocale__QSharedDataPointer_QLocalePrivate(
    QSharedDataPointer<QLocalePrivate> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QSystemLocale * QSystemLocale::next
extern "C" Q_DECL_EXPORT
QSystemLocale *ritual_get_13QSystemLocale4next(QSystemLocale *self) {
  return self->next;
}

//  writes the data member QSystemLocale * QSystemLocale::next
extern "C" Q_DECL_EXPORT
void ritual_set_13QSystemLocale4next(
    QSystemLocale *self,
    QSystemLocale *value) {
  self->next = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSystemLocale, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSystemLocale() {
  return new QMetaType(QMetaType::fromType<QSystemLocale>());
}
