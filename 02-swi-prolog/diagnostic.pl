% =========================================================
% Systeme Expert de Diagnostic PC - TP 3 (SWI-Prolog)
% Chainage avant simple sur les 16 regles (R1..R16)
% =========================================================

:- dynamic fact/1.
:- dynamic fired/1.

% --- Categories et questions (identiques a Python) ---

categorie(alimentation, "Démarrage / alimentation").
categorie(affichage,    "Affichage").
categorie(lenteur,      "Lenteur").
categorie(surchauffe,   "Surchauffe").
categorie(reseau,       "Réseau").

question(alimentation, 1, "L'ordinateur ne s'allume absolument pas ?").
question(alimentation, 2, "L'ordinateur s'allume mais ne démarre pas Windows ?").

question(affichage, 1, "L'écran reste noir alors que l'ordinateur semble allumé ?").
question(affichage, 2, "L'écran affiche des lignes, des couleurs anormales ou clignote ?").

question(lenteur, 1, "L'ordinateur est lent même avec peu de programmes ouverts ?").
question(lenteur, 2, "La lenteur apparaît surtout lorsque plusieurs applications sont ouvertes ?").

question(surchauffe, 1, "L'ordinateur devient très chaud ou son ventilateur tourne fortement ?").
question(surchauffe, 2, "L'ordinateur s'éteint ou ralentit lorsqu'il chauffe ?").

question(reseau, 1, "Le Wi-Fi est visible mais Internet ne fonctionne pas ?").
question(reseau, 2, "La connexion se coupe fréquemment ou est très instable ?").

% --- Base de regles : rule(Id, Conditions, Conclusions, Titre, Cause, Solution) ---

rule(r1, [cat(alimentation), q1(true), q2(true)],
     [cause_group(power_critical), diag(power_0)],
     "Possible panne d'alimentation",
     "Alimentation, câble, batterie ou prise défectueuse.",
     "Vérifiez la prise et le câble. Sur un portable, vérifiez le chargeur. Si le problème persiste, faites contrôler l'alimentation.").

rule(r2, [cat(alimentation), q1(true), q2(false)],
     [cause_group(power_supply), diag(power_0)],
     "Possible panne d'alimentation",
     "Alimentation, câble, batterie ou prise défectueuse.",
     "Vérifiez la prise et le câble. Sur un portable, vérifiez le chargeur. Si le problème persiste, faites contrôler l'alimentation.").

rule(r3, [cat(alimentation), q1(false), q2(true)],
     [cause_group(boot_failure), diag(power_1)],
     "Échec du démarrage système",
     "Fichiers système endommagés ou disque de démarrage inaccessible.",
     "Essayez les options de réparation du démarrage de Windows et vérifiez le disque.").

rule(r4, [cat(alimentation), q1(false), q2(false)],
     [diag(power_general)],
     "Problème de démarrage à identifier",
     "Le symptôme ne permet pas de déterminer une cause unique.",
     "Observez les voyants, les messages affichés et les sons au démarrage. Faites vérifier le matériel si nécessaire.").

rule(r5, [cat(affichage), q1(true)],
     [cause_group(display_link), diag(display_0)],
     "Possible problème d'écran ou de connexion",
     "Écran, câble vidéo ou rétroéclairage défectueux.",
     "Vérifiez les connexions et essayez un écran externe si possible.").

rule(r6, [cat(affichage), q1(false), q2(true)],
     [cause_group(gpu_issue), diag(display_1)],
     "Anomalie graphique",
     "Pilote graphique, écran ou carte graphique.",
     "Redémarrez l'ordinateur et mettez à jour le pilote graphique depuis une source officielle.").

rule(r7, [cat(affichage), q1(false), q2(false)],
     [diag(display_general)],
     "Problème d'affichage non déterminé",
     "Plusieurs causes matérielles ou logicielles sont possibles.",
     "Vérifiez les câbles, les paramètres d'affichage et le fonctionnement sur un autre écran.").

rule(r8, [cat(lenteur), q1(true)],
     [cause_group(system_saturation), diag(slow_0)],
     "Ressources système saturées",
     "Mémoire insuffisante, disque occupé ou applications en arrière-plan.",
     "Fermez les applications inutiles et vérifiez l'utilisation des ressources dans le Gestionnaire des tâches.").

rule(r9, [cat(lenteur), q1(false), q2(true)],
     [cause_group(app_overload), diag(slow_1)],
     "Charge excessive des applications",
     "Trop de programmes simultanés ou applications gourmandes.",
     "Limitez les applications au démarrage et fermez les logiciels inutilisés.").

rule(r10, [cat(lenteur), q1(false), q2(false)],
      [diag(slow_general)],
      "Ralentissement général",
      "Stockage presque plein, logiciels ou ressources système.",
      "Libérez de l'espace disque, vérifiez les mises à jour et analysez le système avec un antivirus fiable.").

rule(r11, [cat(surchauffe), q1(true)],
      [cause_group(cooling_issue), diag(heat_0)],
      "Refroidissement insuffisant",
      "Aérations obstruées, poussière ou ventilation insuffisante.",
      "Placez l'ordinateur sur une surface dure, dégagez les aérations et faites nettoyer le système si nécessaire.").

rule(r12, [cat(surchauffe), q1(false), q2(true)],
      [cause_group(thermal_protection), diag(heat_1)],
      "Protection thermique activée",
      "Température élevée pouvant provoquer ralentissement ou arrêt de protection.",
      "Laissez refroidir l'appareil, vérifiez la ventilation et consultez un technicien si le phénomène persiste.").

rule(r13, [cat(surchauffe), q1(false), q2(false)],
      [diag(heat_general)],
      "Température anormale possible",
      "La ventilation ou la charge processeur peut être en cause.",
      "Surveillez la température avec un outil fiable et vérifiez les aérations.").

rule(r14, [cat(reseau), q1(true)],
      [cause_group(internet_down), diag(network_0)],
      "Problème de connexion Internet",
      "Routeur, fournisseur Internet ou configuration réseau.",
      "Vérifiez le routeur, testez un autre appareil et relancez la connexion.").

rule(r15, [cat(reseau), q1(false), q2(true)],
      [cause_group(unstable_link), diag(network_1)],
      "Connexion réseau instable",
      "Signal faible, interférences ou pilote réseau.",
      "Rapprochez-vous du routeur et vérifiez les pilotes et paramètres réseau.").

rule(r16, [cat(reseau), q1(false), q2(false)],
      [diag(network_general)],
      "Problème réseau non déterminé",
      "La connexion locale ou Internet peut être en cause.",
      "Testez un autre réseau et utilisez l'utilitaire de résolution des problèmes réseau.").

% --- Moteur d'inference (chainage avant) ---

reset_engine :-
    retractall(fact(_)),
    retractall(fired(_)).

conditions_ok([]).
conditions_ok([Cond | Rest]) :-
    fact(Cond),
    conditions_ok(Rest).

add_facts([]).
add_facts([F | Rest]) :-
    ( fact(F) -> true ; assertz(fact(F)) ),
    add_facts(Rest).

forward_chain(Trace) :-
    (   rule(Id, Conds, Conclusions, _, _, _),
        \+ fired(Id),
        conditions_ok(Conds)
    ->  assertz(fired(Id)),
        add_facts(Conclusions),
        forward_chain(RestTrace),
        Trace = [Id | RestTrace]
    ;   Trace = []
    ).

% --- Diagnostic interactif ---

ask_bool(Cat, Num, Bool) :-
    question(Cat, Num, Texte),
    format("~w (oui/non) : ", [Texte]),
    read_line_to_string(user_input, Raw),
    string_lower(Raw, Lower),
    (   member(Lower, ["o", "oui", "y", "yes", "true", "1"])
    ->  Bool = true
    ;   Bool = false
    ).

start :-
    reset_engine,
    nl,
    writeln("=== Systeme Expert de Diagnostic PC (SWI-Prolog) ==="),
    writeln("1. Démarrage / alimentation"),
    writeln("2. Affichage"),
    writeln("3. Lenteur"),
    writeln("4. Surchauffe"),
    writeln("5. Réseau"),
    write("Choisissez une categorie (1-5) : "),
    read_line_to_string(user_input, Choice),
    map_category(Choice, Cat),
    ask_bool(Cat, 1, Q1),
    ask_bool(Cat, 2, Q2),
    assertz(fact(cat(Cat))),
    assertz(fact(q1(Q1))),
    assertz(fact(q2(Q2))),
    forward_chain(Trace),
    last_matched_rule(Trace, RuleId),
    rule(RuleId, _, _, Titre, Cause, Solution),
    nl,
    format("Diagnostic : ~w~n", [Titre]),
    format("Cause      : ~w~n", [Cause]),
    format("Solution   : ~w~n", [Solution]),
    format("Regles declenchees : ~w~n", [Trace]).

map_category("1", alimentation).
map_category("2", affichage).
map_category("3", lenteur).
map_category("4", surchauffe).
map_category("5", reseau).
map_category(_, alimentation).

last_matched_rule([Last], Last) :- !.
last_matched_rule([_ | Rest], Last) :-
    last_matched_rule(Rest, Last).
