//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/q20functional.h, Qt 6.12.0. Edited by hand on 2026-11-25: added by
//  hand, instances of templates of the class: 5. Kept as it is when the
//  generator runs again.
#include <QtCore/qglobal.h>
#if !(defined(__cpp_lib_ranges))
#include <QtCore/q20functional.h>
#include <QtCore/qstring.h>
#include <QtCore/qvariant.h>

//  q20::identity::~identity()
extern "C" Q_DECL_EXPORT
void ritual_ZN3q208identityD1Ev(q20::identity *self) {
  delete self;
}

//  int &q20::identity::operator()<int &>(int &t) const
extern "C" Q_DECL_EXPORT
int * ritual_ZNK3q208identityclIRiEEOT_S4_(
    const q20::identity *self,
    int *t) {
  return &(self->operator()<int &>(*t));
}

//  double &q20::identity::operator()<double &>(double &t) const
extern "C" Q_DECL_EXPORT
double * ritual_ZNK3q208identityclIRdEEOT_S4_(
    const q20::identity *self,
    double *t) {
  return &(self->operator()<double &>(*t));
}

//  bool &q20::identity::operator()<bool &>(bool &t) const
extern "C" Q_DECL_EXPORT
bool * ritual_ZNK3q208identityclIRbEEOT_S4_(
    const q20::identity *self,
    bool *t) {
  return &(self->operator()<bool &>(*t));
}

//  QString &q20::identity::operator()<QString &>(QString &t) const
extern "C" Q_DECL_EXPORT
QString * ritual_ZNK3q208identityclIR7QStringEEOT_S5_(
    const q20::identity *self,
    QString *t) {
  return &(self->operator()<QString &>(*t));
}

//  QVariant &q20::identity::operator()<QVariant &>(QVariant &t) const
extern "C" Q_DECL_EXPORT
QVariant * ritual_ZNK3q208identityclIR8QVariantEEOT_S5_(
    const q20::identity *self,
    QVariant *t) {
  return &(self->operator()<QVariant &>(*t));
}

#endif  // !(defined(__cpp_lib_ranges))

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if !(defined(__cpp_lib_ranges))

//  q20::identity::identity()
extern "C" Q_DECL_EXPORT
q20::identity *ritual_ZN3q208identityC1Ev() {
  return new q20::identity();
}

//  q20::identity::identity(const q20::identity &other)
extern "C" Q_DECL_EXPORT
q20::identity *ritual_ZN3q208identityC1ERKS0_(const q20::identity *other) {
  return new q20::identity(*other);
}

#endif  // !(defined(__cpp_lib_ranges))

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if !(defined(__cpp_lib_ranges))

//  the QMetaType of q20::identity, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_q20_identity() {
  return new QMetaType(QMetaType::fromType<q20::identity>());
}

#endif  // !(defined(__cpp_lib_ranges))
