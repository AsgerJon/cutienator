//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/6.12.0/QtWidgets/private/qmdiarea_p.h, Qt 6.12.0. Changes made
//  here are lost.
#include <QtWidgets/qtwidgetsglobal.h>
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#if QT_CONFIG(mdiarea)
#if QT_CONFIG(mdiarea)
#include <QtWidgets/private/qtwidgetsglobal_p.h>
#include <QtWidgets/QtWidgets>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtWidgets/private/qmdiarea_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qrect.h>
#include <cstring>

//  A QMdi::Rearranger that Python can take functions over in. Every QMdi::Rearranger
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(mdiarea)
typedef void (*CuteQMdi_RearrangerCall0)(const void *, QList<QWidget *> *, const QRect *, int *);
#endif  // QT_CONFIG(mdiarea)
#if QT_CONFIG(mdiarea)
typedef int (*CuteQMdi_RearrangerCall1)(const void *, int *);
#endif  // QT_CONFIG(mdiarea)
class CuteQMdi_Rearranger : public QMdi::Rearranger {
public:
  using QMdi::Rearranger::Rearranger;
  void *taken[2] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(mdiarea)
    if (!std::strcmp(key, "_ZNK4QMdi10Rearranger9rearrangeER5QListIP7QWidgetERK5QRect")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(mdiarea)
#if QT_CONFIG(mdiarea)
    if (!std::strcmp(key, "_ZNK4QMdi10Rearranger4typeEv")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(mdiarea)
    return false;
  }

#if QT_CONFIG(mdiarea)
  //  void QMdi::Rearranger::rearrange(QList<QWidget *> &widgets, const
  //      QRect &domain) const
  void rearrange(
      QList<QWidget *> &widgets,
      const QRect &domain) const override {
    if (taken[0]) {
      int handled = 0;
      CuteQMdi_RearrangerCall0 call = reinterpret_cast<CuteQMdi_RearrangerCall0>(taken[0]);
      call(this, &widgets, &domain, &handled);
      if (handled) return;
    }
  }
#endif  // QT_CONFIG(mdiarea)

#if QT_CONFIG(mdiarea)
  //  Type QMdi::Rearranger::type() const
  QMdi::Rearranger::Type type() const override {
    if (taken[1]) {
      int handled = 0;
      CuteQMdi_RearrangerCall1 call = reinterpret_cast<CuteQMdi_RearrangerCall1>(taken[1]);
      int given = call(this, &handled);
      if (handled) return static_cast<QMdi::Rearranger::Type>(given);
    }
    return QMdi::Rearranger::Type();
  }
#endif  // QT_CONFIG(mdiarea)
};

//  void QMdi::Rearranger::rearrange(QList<QWidget *> &widgets, const QRect
//      &domain) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK4QMdi10Rearranger9rearrangeER5QListIP7QWidgetERK5QRect(
    const QMdi::Rearranger *self,
    QList<QWidget *> *widgets,
    const QRect *domain) {
  self->rearrange(*widgets, *domain);
}

//  Type QMdi::Rearranger::type() const
extern "C" Q_DECL_EXPORT
QMdi::Rearranger::Type ritual_ZNK4QMdi10Rearranger4typeEv(
    const QMdi::Rearranger *self) {
  return self->type();
}

//  QMdi::Rearranger::~Rearranger()
extern "C" Q_DECL_EXPORT
void ritual_ZN4QMdi10RearrangerD1Ev(QMdi::Rearranger *self) {
  delete self;
}

//  a Python function taken by a CuteQMdi_Rearranger, for the function named
//      by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QMdi_Rearranger(
    QMdi::Rearranger *self,
    const char *key,
    void *call) {
  return static_cast<CuteQMdi_Rearranger *>(self)->take(key, call);
}

#endif  // QT_CONFIG(mdiarea)
#endif  // QT_CONFIG(mdiarea)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(mdiarea)
#if QT_CONFIG(mdiarea)
#include <QtCore/qlist.h>

//  QList<QMdi::Rearranger *>::QList()
extern "C" Q_DECL_EXPORT
QList<QMdi::Rearranger *> *ritual_list_make_QMdi__Rearranger_ptr() {
  return new QList<QMdi::Rearranger *>();
}

//  void QList<QMdi::Rearranger *>::append(const QMdi::Rearranger * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QMdi__Rearranger_ptr(
    QList<QMdi::Rearranger *> *self,
    QMdi::Rearranger *element) {
  self->append(element);
}

//  qsizetype QList<QMdi::Rearranger *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QMdi__Rearranger_ptr(
    const QList<QMdi::Rearranger *> *self) {
  return self->size();
}

//  const QMdi::Rearranger * &QList<QMdi::Rearranger *>::at(qsizetype i)
//      const
extern "C" Q_DECL_EXPORT
QMdi::Rearranger *ritual_list_at_QMdi__Rearranger_ptr(
    const QList<QMdi::Rearranger *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QMdi::Rearranger *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QMdi__Rearranger_ptr(QList<QMdi::Rearranger *> *self) {
  delete self;
}

#endif  // QT_CONFIG(mdiarea)
#endif  // QT_CONFIG(mdiarea)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(mdiarea)
#if QT_CONFIG(mdiarea)

//  QMdi::Rearranger::Rearranger()
extern "C" Q_DECL_EXPORT
QMdi::Rearranger *ritual_ZN4QMdi10RearrangerC1Ev() {
  return new CuteQMdi_Rearranger();
}

#endif  // QT_CONFIG(mdiarea)
#endif  // QT_CONFIG(mdiarea)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(mdiarea)
#if QT_CONFIG(mdiarea)

//  the QMetaType of QMdi::Rearranger, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QMdi_Rearranger() {
  return new QMetaType(QMetaType::fromType<QMdi::Rearranger>());
}

//  the QMetaType of QList<QMdi::Rearranger *>, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QMdi__Rearranger_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QMdi::Rearranger *>>());
}

//  the QMetaSequence of QList<QMdi::Rearranger *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QMdi__Rearranger_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QMdi::Rearranger *>>());
}

#endif  // QT_CONFIG(mdiarea)
#endif  // QT_CONFIG(mdiarea)
